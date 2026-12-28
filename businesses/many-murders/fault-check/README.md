# Many Murders: daily fault check

Stage 12 of `LAUNCH.md`, tester's job. Run once a day by the engine's daily run.

1. `bash pages.sh`: every public page answers, the checkout names Stripe, a wrong address gives 404.
2. Run `data.sql` on the engine's database: counts of things that are stuck. It reads counts only, never a name, address or message.
3. Add one line to `log.md`: date, pages result, each count.

## What to do with a result
- All pages ok and every fault count 0: write the line, tell nobody.
- A fault: file a task for the debugger with the line that failed. Tell the owner only if it is still there on the next run, or at once if customers cannot buy or a running game is stuck.
- "info" rows are for reading, not faults by themselves.

## What this check does not do yet
- It does not buy anything. With real payments on there are no test cards, so a purchase check needs a separate test path in the app (board task for the builder).
- It does not send a message on WhatsApp, Instagram or email. It only sees messages that arrived and were not answered.
- It does not look at the site through the domain itself; cloud sessions can reach only the first address.
- It does not read the host's error log.
