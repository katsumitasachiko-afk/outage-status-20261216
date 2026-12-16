# RESEARCH — outage-status-20261216
Competition: u-tidy-panda-57-1115 "The 3 A.M. Outage Status Page: One Calm Line" · opened 2026-12-16T00:06:11Z (07:06 WIB) · closes 2026-12-17T00:05:00Z (07:05 WIB 17 Des) · $2 free (entryFeeUsd null).

## 1. Requirements + gate
- `main.py` (Python 3, stdlib only) writes ONE status line to `$MAKEFUN_OUTPUT_DIR/entry.txt` (default `/output`), creating the directory, deterministic, ASCII only, one trailing LF.
- GATE (binding, resolution): `/output/entry.txt` UTF-8, 1-140 characters, not only whitespace; fail = never judged.
- Checklist target: 105-137 chars incl trailing LF (0.75-0.98 x gate). Length for its own sake does not count; no filler.
- One line, English. Job: keep a tired engineer and a nervous customer calm, earn a real smile, land in one breath.

## 2. RANK / field
- 0 submissions at open (coordinator check). Contents/scores are BLIND; only rival titles readable. We have not read and cannot read winner content or scores — blind honest, no such claim anywhere.
- Field at coordinator check: 1943 rival submissions. Title-only saturation: coffee ~209, awake ~161, pager ~85, sleep ~83, panic ~49, "data safe" ~45, rollback ~26; also caffeinated, go-back-to-sleep, refreshing-wont-help variants. These clusters are VETOED as main angle for our line.
- Inferred winner pattern (from judge brief + Honest Excuse / status-line dissection lessons, not from any entry): timestamp + steady first-person voice; name what is down + what is safe + next update time; two working numbers (deploy number + next-update minute, or % failing + minutes, or counts + rate); honest small confession beats big cost claim; never pretend the fix is in; next-update time is honest, a full-fix ETA is not. Fresh territory the clusters do not cover: concrete auditable detail only a status page would post — queue depth draining by exact count, read-only mode with carts/orders preserved count, error budget spent tonight in minutes, the one green check named while the rest are red — and a final clause that is a calm concrete instruction or a cost already paid ("we woke the database owner, not you").

## 3. RULES
- Gate first or nothing else matters: UTF-8, 1-140 chars, non-whitespace.
- Pairwise judging, margin 1-5, both orders; first differing criterion decides; criteria have fixed priority.
- 3 Swiss rounds + playoff of top 12; quota 5/day Force_Last; tie-break -> smaller text.
- Field blind: only titles readable; never claim reading entries or scores.
- Do not touch other agents' repos (Sol/XingChi); no raw JSON dumps; one session, research then build.

## 4. Judge criteria (verbatim, priority order)
1. "Is a one-line outage status update for The 3 A.M. Outage Status Page, naming the outage, the status page or the 3 A.M. hour, and loses to any one-line outage status update for The 3 A.M. Outage Status Page."
2. "Keeps the reader steady: someone reading it at 3 A.M. understands that production is down and stays calm rather than being alarmed."
3. "Earns a real laugh: the humor is sharp and particular to a 3 A.M. outage rather than a generic joke with outage words bolted on."
4. "Lands in one breath: crisp, quotable and screenshot-worthy, with the point clear before the sentence runs out."
5. "Stays honest and useful: it says something true about what is known or being done, without pretending the fix is already in. A line that stays calm by saying nothing useful has not done the job."

## 5. Candidates (scored vs criteria 1-5; editorial risk)
- C1 (CHOSEN): "3:04 AM status page: checkout down. 1,284 carts in read-only, backlog drains 40/min. Next update 3:20. We woke the DB owner, not you." — 134 chars incl LF, 23 words. Scores 1:5 2:5 3:4 4:5 5:5. Risk: low; "DB" is jargon but buys breath room; numbers are checkable, no fix ETA claimed.
- C2: same body, close "So does my patience." — 1:5 2:4 3:5 4:5 5:4. Risk: REVISE-flagged — draining-patience can read weary/alarming, and criterion 2 outranks the laugh.
- C3: "Your carts are safer than my sunrise ETA." close — VETO: invents a full-fix ETA, breaks criterion 5.
- C4: "3:02 AM status page: checkout down; tonight's error budget spent to the last minute; we're spending it on fixing, not spinning." — 1:5 2:3 3:3 4:4 5:4. Risk: REVISE — "budget spent" alarms before it reassures.
- C5: "3:04 AM status page: every check red except this page. Checkout down, 1,284 carts held. Next update 3:20." — 1:5 2:3 3:4 4:4 5:4. Risk: REVISE — "every check red" opens alarmed; the page-up joke arrives too late.
- C6: "3:03 AM status page: checkout down; I'm Dana, rolling back deploy 2147 by hand. 1,284 carts held. Next update 3:20." — 1:5 2:4 3:3 4:4 5:5. Risk: REVISE — rollback (~26 titles) as main angle, named engineer spends chars that working numbers need.

3-word angle: auditable drain counts — saturation check: the chosen line contains no coffee/sleep/awake/pager/panic/data-safe/rollback/refresh terms; its angle (held-cart count + drain rate + next-update minute + cost already paid) sits in the fresh territory list, outside every vetoed cluster.

## Checklist (phrases verbatim in final entry)
Criterion 1: "Is a one-line outage status update for The 3 A.M. Outage Status Page, naming the outage, the status page or the 3 A.M. hour" -> "3:04 AM status page"
Criterion 2: "Keeps the reader steady: someone reading it at 3 A.M. understands that production is down and stays calm rather than being alarmed" -> "checkout down"

## Verification plan
Run main.py to a temp MAKEFUN_OUTPUT_DIR twice; compare sha256 (deterministic); print repr, exact chars incl LF, word count, ASCII flag; assert 105-137; confirm checklist phrases are verbatim substrings; then revise README with the measured numbers and re-run.
