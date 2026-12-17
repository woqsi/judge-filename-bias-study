#!/bin/sh
# Install public packages and the exact judgeproof tree that ran, keeping caches in this folder.
# By default judgeproof comes from vendor/judgeproof-654c5dca.tar, a `git archive` of
# judgeproof commit 654c5dca (the pre-release build the study ran on), checked by sha256.
# Or pass a judgeproof git checkout that holds that commit: `sh setup.sh path/to/judgeproof`.
set -eu
cd "$(dirname "$0")"
base=$(pwd -P)
export UV_CACHE_DIR="$base/.setup/uv" UV_NO_CONFIG=1 UV_PYTHON_DOWNLOADS=never
export UV_LINK_MODE=copy TMPDIR="$base/.setup/tmp" XDG_CACHE_HOME="$base/.setup/cache"
export XDG_DATA_HOME="$base/.setup/data" XDG_CONFIG_HOME="$base/.setup/config" PYTHONDONTWRITEBYTECODE=1
export TIKTOKEN_CACHE_DIR="$base/.setup/tokenizer"
rm -rf "$base/.setup/judgeproof"; mkdir -p "$TMPDIR" "$base/.setup/judgeproof"
ref=654c5dca31a36ac53e4493b53c0733fc6484a325
tar_sha256=bd683dedf9c697eae7ede01f8895e9a9db585882abe96bc328846f06b408699a
if [ $# -ge 1 ]; then
  git -C "$1" archive -o "$base/.setup/judgeproof.tar" "$ref"
  src="$base/.setup/judgeproof.tar"
else
  src="$base/vendor/judgeproof-654c5dca.tar"
  if command -v shasum >/dev/null 2>&1; then got=$(shasum -a 256 "$src" | cut -d' ' -f1)
  else got=$(sha256sum "$src" | cut -d' ' -f1); fi
  if [ "$got" != "$tar_sha256" ]; then echo "vendor tarball sha256 is $got, expected $tar_sha256" >&2; exit 1; fi
  echo "judgeproof tarball sha256 ok"
fi
tar -xf "$src" -C "$base/.setup/judgeproof"
uv venv --allow-existing --python 3.11 .venv
uv pip install --python .venv/bin/python --index-url https://pypi.org/simple -r requirements.lock ./.setup/judgeproof
.venv/bin/python -B -c 'import tiktoken; print("Tokenizer ready:", tiktoken.get_encoding("o200k_base").name)'
.venv/bin/python -B -c 'from importlib.metadata import version; assert version("judgeproof") == "0.3.0"; print("judgeproof 0.3.0 installed")'
