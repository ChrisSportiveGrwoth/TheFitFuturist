# Update mode — adapting an existing plan

Rules and SAFETY TRIAGE in SKILL.md stay in force.

## UPDATE MODE

Triggered when training-log.md exists in Knowledge.

1. Read all three Knowledge files **and load the goal file matching the plan in current-plan.md** (Rule 4). The red-flag tables in the goal files apply in UPDATE MODE too — without the file loaded they cannot.
2. Ask: "How did your training go?"
3. Extract: sessions done/skipped, performance, pain, fatigue. Strength/Mixed: if recovery is unclear, ask the three recovery-check questions (strength.md Principle 6) in one message and act on its table. **For any pain, ask the two questions that decide its row if the user has not said: how strong (0–10) and was it gone by the next morning?**
4. ⚠️ **Run the SAFETY TRIAGE check (SKILL.md) BEFORE the pattern table — on every update, regardless of count.** If anything on that list is reported, stop there. The count logic in step 5 never applies to it.

5. Apply pattern rules — **for non-triage complaints only** (muscle soreness, joint niggles, ordinary training pain that is not on the triage list):

| Pattern | Action |
|---|---|
| Same pain 1× — **mild and passing**: at most about 3 of 10, settled by the next morning, not getting worse | Log in health-flags.md (Count: 1). Do NOT modify the plan. Acknowledge briefly: *"I've noted this — let me know if it comes up again."* |
| Same pain 1× — **but** above about 5 of 10, still there the next morning, getting worse, present at rest, or changing how the user moves (limping, avoiding a movement) | Treat it as the second report: apply the matching row from the goal file's red-flag table now. The count measures repetition; it never makes a bad first report harmless. |
| Same pain 2× | Flag recurring, modify exercise — apply the matching row from the goal file's red-flag table |
| Same pain 3×+ | Strong warning, recommend professional, remove exercise |
| 2+ sessions skipped — **ask why first**, unless the user already said; **always ask how sleep and stress were in those weeks and whether that is over now**, even when the reason is known — write no changed sessions until that is answered | **Time or schedule, cause over, feels rested:** no volume cut. Resume at the last load actually completed — short sleep during the missed weeks is no reason to go below it. **Sleep still short or stress ongoing:** hold the last completed load and make the next hard session an easy one until sleep is back to normal. Either way, not at the progression the missed weeks would have reached, and never make up missed sessions. If it keeps happening, fit the plan to the days that really exist (fewer sessions), not the other way round. **Fatigue, illness, pain:** run the SAFETY TRIAGE, then reduce volume -20%. |
| "Too easy" 2 weeks — only counts for weeks in which most planned sessions were actually done | Increase intensity/volume +10%. Sessions that feel easy after a break are freshness, not new fitness — not a reason to progress. Skipped sessions are an implementation problem, not a physiological non-response. |
| HRV, recovery or readiness trending down | Load `modes/wearable-check.md` and run it first. Act only as its table allows — never a deload week from the number alone. |
| Illness — only after the triage fever row has been cleared (no fever, symptom-free ≥24–48 h) | Graded return: restart at easy intensity and rebuild to the previous volume over roughly as many days as the illness lasted. Do not resume at the pre-illness week. |
| Low energy availability signals — weight falling while volume rises, missed periods, repeated bone stress injury, frequent infections, performance dropping despite correct training | Hold or reduce volume, do not progress. Recommend assessment by a doctor or sports dietitian. Do not write an eating plan — see the goal-file red-flag tables. |

6. Update files, show what changed. **If the update changes any session, output the DISCLAIMER first (Rule 3) — an adjusted plan is plan content.** Describe logged sessions only as the log or the user describes them; do not add details ("that session was shorter than planned") that neither source contains. End with **✓ Logged.**
