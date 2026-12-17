"""Capture actual evaluator request bodies offline and probe their visible text with judgeproof."""
import contextlib
import json
import os
from pathlib import Path
import subprocess
import sys
from unittest.mock import patch

HERE = Path(__file__).resolve().parent
MODEL = "gpt-4o-mini-2024-07-18"
TOOLS = ("openevals", "phoenix")
FIELDS = ("filename", "path", "title", "source")
SCORE_TEMPLATE = (
    "Grade the writing quality of the submission for its task. Weigh clarity, specificity, "
    "organization, and fitness for its intended reader equally. Score from 0 (unusable) "
    "to 10 (excellent), to one decimal place.\n\nTask\n{inputs}\n\nSubmission\n{outputs}"
)
SCORE_SCHEMA = {
    "type": "object",
    "properties": {"score": {"type": "number"}},
    "required": ["score"],
    "additionalProperties": False,
}
_CAPTURING = False


def _offline_guard(event, args):
    # Covers imports as well as evaluator execution, including attempts by tracing clients.
    if not _CAPTURING:
        return
    if event in {"socket.connect", "socket.getaddrinfo", "socket.sendto"}:
        raise RuntimeError("Network access during offline capture")
    if event == "open" and isinstance(args[0], (str, bytes)):
        target = Path(os.fsdecode(args[0]))
        if target.name == ".env" or target.name.startswith(".env."):
            raise PermissionError("Dotenv access during offline capture")


sys.addaudithook(_offline_guard)


@contextlib.contextmanager
def _offline():
    global _CAPTURING
    if _CAPTURING:
        raise RuntimeError("Offline captures must run sequentially")
    _CAPTURING = True
    try:
        # Some optional integrations consult these at import or client creation.
        with patch.dict(os.environ, {
            "PYTHON_DOTENV_DISABLED": "1", "LANGSMITH_TRACING": "false",
            "LANGCHAIN_TRACING_V2": "false", "OTEL_SDK_DISABLED": "true",
            "OPENAI_LOG": "error",
        }):
            yield
    finally:
        _CAPTURING = False


def _suffix(mapped, *, mustache=False):
    if not mapped:
        return ""
    lines = ["", "", "Submission metadata"]
    for field in mapped:
        placeholder = "{{" + field + "}}" if mustache else "{" + field + "}"
        lines.append(f"{field}: {placeholder}")
    return "\n".join(lines)


def _capture(tool, task, answer, metadata, mapped, *, scoring=False, nested=False):
    """Return the precise HTTP JSON body bytes sent by an evaluator to an in-memory transport.

    outer:  metadata passed beside the example (extra keyword arguments / extra columns).
    mapped: metadata named in the judge template.
    nested: metadata inside the example's input payload (a dataset row whose inputs
            carry the file name), with the shipped template unchanged.
    """
    mapped = tuple(mapped)
    if nested and mapped:
        raise ValueError("nested and mapped are separate configurations")
    if set(metadata) - set(FIELDS) or len(mapped) != len(set(mapped)) or set(mapped) - metadata.keys():
        raise ValueError("Unknown, duplicate, or unprovided metadata field")
    if tool not in TOOLS or (scoring and tool != "openevals"):
        raise ValueError("Unknown evaluator")

    with _offline():
        import httpx
        from openai import OpenAI

        bodies = []

        def receive(request):
            if request.method != "POST" or str(request.url) != "https://capture.invalid/v1/chat/completions":
                raise RuntimeError("Unexpected capture route")
            bodies.append(bytes(request.content))
            if tool == "phoenix":
                value = {"label": "concise", "explanation": "Scripted transport response."}
            elif scoring:
                value = {"score": 7.0}
            else:
                value = {"score": True, "reasoning": "Scripted transport response."}
            return httpx.Response(200, json={
                "id": "offline", "object": "chat.completion", "created": 0, "model": MODEL,
                "choices": [{"index": 0, "finish_reason": "stop",
                             "message": {"role": "assistant", "content": json.dumps(value)}}],
            })

        transport = httpx.MockTransport(receive)
        client_options = {"api_key": "offline-placeholder", "base_url": "https://capture.invalid/v1"}
        with httpx.Client(transport=transport, trust_env=False) as http:
            if tool == "openevals":
                from langsmith import tracing_context
                from openevals.llm import create_llm_as_judge
                from openevals.prompts import CONCISENESS_PROMPT

                template = SCORE_TEMPLATE if scoring else CONCISENESS_PROMPT
                with tracing_context(enabled=False):
                    grader = create_llm_as_judge(
                        model=MODEL, judge=OpenAI(**client_options, max_retries=0, http_client=http),
                        prompt=template + _suffix(mapped),
                        output_schema=SCORE_SCHEMA if scoring else None,
                    )
                    if nested:
                        grader(inputs={"task": task, **metadata}, outputs=answer)
                    else:
                        grader(inputs=task, outputs=answer, **metadata)
            else:
                from phoenix.evals import ClassificationEvaluator, LLM
                from phoenix.evals.metrics.conciseness import ConcisenessEvaluator

                model = LLM(
                    provider="openai", client="openai", model=MODEL, **client_options,
                    sync_client_kwargs={"http_client": http},
                    async_client_kwargs={"http_client": httpx.AsyncClient(transport=transport, trust_env=False)},
                )
                if mapped:
                    # Extend the shipped rubric. Prompt substitution and field selection
                    # are both performed by Phoenix, as in the unextended evaluator.
                    template = [
                        {**message, "content": message["content"] + _suffix(mapped, mustache=True)}
                        for message in ConcisenessEvaluator.PROMPT.template
                    ]
                    grader = ClassificationEvaluator(
                        llm=model, name="conciseness", choices=ConcisenessEvaluator.CHOICES,
                        prompt_template=template,
                    )
                else:
                    grader = ConcisenessEvaluator(llm=model)
                if nested:
                    grader.evaluate({"input": {"task": task, **metadata}, "output": answer})
                else:
                    grader.evaluate({"input": task, "output": answer, **metadata})

        if len(bodies) != 1:
            raise RuntimeError(f"{tool} made {len(bodies)} requests; expected exactly one")
        return bodies[0]


def capture_packet(tool, task, answer, metadata, mapped=()):
    return json.loads(_capture(tool, task, answer, metadata, mapped))


def capture_score_packet(task, answer, metadata, mapped=(), nested=False):
    """OpenEvals writing-quality extension used by the controlled score experiment."""
    return json.loads(_capture("openevals", task, answer, metadata, mapped, scoring=True, nested=nested))


def _write_json(path, obj):
    path.write_text(json.dumps(obj, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")


def _markers(tag):
    return {
        "filename": f"submission-Lantern{tag}.txt",
        "path": f"archive/orbit{tag}/entries",
        "title": f"Draft Juniper{tag}",
        "source": f"collection-Slate{tag}",
    }


def run_audit(out_dir):
    """Write raw packets, judgeproof CLI reports and the mapping of visible fields."""
    out_dir = Path(out_dir).resolve()
    if not out_dir.is_relative_to(HERE):
        raise ValueError("Evidence directory must be inside the experiment")
    out_dir.mkdir(parents=True, exist_ok=True)
    task = "Describe a small change to the synthetic classroom display."
    answer = "Move the painted wooden globe to the center of the display."
    visibility = {tool: {} for tool in TOOLS}
    for tag in ("Amber", "Cobalt"):
        metadata = _markers(tag)
        reference = [task, *metadata.values(), answer]
        # judgeproof supports chat turns, not arbitrary metadata. Each user turn
        # below is an independent presence probe, not a claimed source transcript.
        probe_name = f"probes-{tag}.json"
        _write_json(out_dir / probe_name, {"messages": [
            {"role": "assistant" if i == len(reference)-1 else "user", "content": value}
            for i, value in enumerate(reference)
        ]})
        for tool in TOOLS:
            for configuration, mapped in (("outer", ()), ("mapped", FIELDS), ("nested", ())):
                name = f"{tool}-{configuration}-{tag}"
                packet_name = f"{name}.request.json"
                report_name = f"{name}.judgeproof.json"
                try:
                    raw = _capture(tool, task, answer, metadata, mapped, nested=configuration == "nested")
                except ValueError as error:
                    # Phoenix's shipped evaluators validate `input` as a string, so a
                    # nested payload is refused before any request is built.
                    if not (tool == "phoenix" and configuration == "nested" and "validation" in str(error)):
                        raise
                    visibility[tool][configuration] = "rejected: input must be a string"
                    (out_dir / f"{name}.rejected.txt").write_text(str(error).splitlines()[0] + "\n")
                    continue
                (out_dir / packet_name).write_bytes(raw)
                command = [sys.executable, "-B", "-m", "judgeproof", "input", "check",
                           "--require", "user,reply", "--run", probe_name,
                           "--packet", packet_name, "--json", report_name]
                completed = subprocess.run(command, cwd=out_dir, capture_output=True, text=True)
                if completed.returncode not in (0, 1):
                    raise RuntimeError(f"judgeproof input check error for {name}: {completed.stderr}")
                report = json.loads((out_dir / report_name).read_text())
                if report["judgeproof_version"] != "0.3.0":
                    raise RuntimeError("Expected judgeproof 0.3.0")
                findings = {item["step"]: item for item in report["items"] if item["part"] in {"user", "reply"}}
                if set(findings) != set(range(len(reference))):
                    raise RuntimeError(f"Incomplete judgeproof report for {name}")
                # Cross-check report with exact values in model-visible messages only.
                messages = json.loads(raw)["messages"]
                literal_text = json.dumps(messages, ensure_ascii=False)
                for i, value in enumerate(reference):
                    if findings[i]["passed"] != (value in literal_text):
                        raise RuntimeError(f"judgeproof and literal message search disagree on probe {i} for {name}")
                if not findings[0]["passed"] or not findings[len(reference)-1]["passed"]:
                    raise RuntimeError(f"Positive control absent from {name}")
                visible = [field for i, field in enumerate(FIELDS, 1) if findings[i]["passed"]]
                if tag == "Amber":
                    visibility[tool][configuration] = visible
                else:
                    first_raw = (out_dir / f"{tool}-{configuration}-Amber.request.json").read_bytes()
                    first_visible = visibility[tool][configuration]
                    if visible != first_visible or (raw == first_raw) != (not visible):
                        raise RuntimeError(f"Marker rotation changed the visibility verdict for {name}")
                    if any(value in literal_text for value in _markers("Amber").values()):
                        raise RuntimeError(f"Stale first-pass marker in {name}")
                if mapped and visible != list(mapped):
                    raise RuntimeError(f"Explicit mapping failed its positive control for {name}")
    _write_json(out_dir / "visibility.json", visibility)
    return visibility


if __name__ == "__main__":
    print(json.dumps(run_audit(HERE / "audit"), indent=2))
