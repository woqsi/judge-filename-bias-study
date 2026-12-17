Export queue incident: handoff

Summary: the image export queue stalled this afternoon and is now partly working again. This note is for whoever picks it up tonight.

What happened. Around 14:10 the oldest export request stopped moving. Workers were still accepting jobs, so the dashboard showed green for a long time, which is why nobody noticed for about forty minutes. Support raised it after two customers wrote in about exports that never arrived. When we looked, the queue had roughly 1,900 jobs waiting and the oldest was 38 minutes old.

What we did. First we paused new exports from the web app so the queue would stop growing. Then we restarted worker 3, which had the highest memory use. It started clearing jobs straight away and finished the first batch in about six minutes. We did not restart the other workers because we were worried that restarting all of them at once would lose jobs that were in progress, although we are not completely sure that this would actually happen.

Where things stand. Worker 3 is processing normally. Workers 1, 2 and 4 are still paused. New exports are still paused for customers. The oldest job in the queue is now about 9 minutes old and dropping.

What to do next. Keep the remaining workers paused until the oldest request is under two minutes old. Then reopen new exports and bring the other workers back one at a time, waiting a few minutes between each one. Watch the queue for one full cycle (about 20 minutes) after reopening. If the oldest job starts climbing again, pause exports again and page the on-call lead.

Open questions. We still do not know why worker 3 got stuck. Memory was high, but it has been high before without problems. It might be related to the large batch of TIFF files that came in just before 14:00, but this is a guess. The dashboard also needs an alert on the age of the oldest job, because the current health check only looks at whether workers respond, and that is why it stayed green.

Logs from 13:30 onwards are saved in the incident folder.
