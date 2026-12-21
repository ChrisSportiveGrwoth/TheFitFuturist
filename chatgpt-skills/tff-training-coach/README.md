# TFF Training Coach — ChatGPT edition

A ready-to-upload ChatGPT skill for personalized, evidence-based training plans:
running, strength, and mixed (concurrent) goals. It runs a structured assessment
first, then writes the plan, then adapts it from what you report back.

Derived from the [TFF Training Plan Skill v2.5.1](../../claude-skills/tff-trainingsplan-skill/)
for Claude, with the v2.6.0 wearable data check and update-mode changes the v2.7.0 preference and intake-health rules, and the v2.8.0 heart-rate zone fix and safety additions ported. Same sports-science core, same safety triage. The differences are
documented in [DEVIATIONS.md](./DEVIATIONS.md) — read that file before assuming
the two editions behave identically.

Version: **2.8.0-chatgpt.1**

## Before you start: can your account install this?

OpenAI currently documents skills for **Business, Enterprise, Healthcare and Edu**
accounts. Free, Go, Plus and Pro are not listed as supported plans. The rollout has
been uneven, so check your own account rather than assuming from the plan name:

> Sidebar → **Plugins** → **Skills** tab → **Create** → **Upload from your computer**

If that path does not exist for you, the skill cannot be installed on your account
yet — no workaround changes that, including asking ChatGPT to build one for you.
Use the project fallback below instead.

## Install (about 2 minutes)

1. Download `tff-training-coach.zip` from the
   [latest release](https://github.com/ChrisSportiveGrwoth/TheFitFuturist/releases/latest).
2. In ChatGPT: **Plugins → Skills → Create → Upload from your computer**.
3. Wait for the upload scan to finish.
4. Start a new chat and describe your training goal. ChatGPT picks the skill up
   from the request; you can also select it explicitly.

## If your account has no Skills tab: the project route

Projects work on every plan, including Free, and `project-setup/` holds both
pieces ready to use. Nothing needs shortening or editing.

1. Create a project in ChatGPT.
2. Open `project-setup/PROJECT-INSTRUCTIONS.md`, copy the whole file, and paste it
   into the project's instructions field. It is written to fit the 8,000-character
   limit with room to spare.
3. Upload `project-setup/tff-training-reference.md` as a project file. That one
   file carries running, strength and mixed together, so the route fits inside the
   Free tier's five-file limit and still leaves room for the three tracking files
   you will save later. File limits per project: 5 on Free, 25 on Plus and Go, 40
   on Pro and above.
4. Run every training chat inside that project.

This is a slightly weaker setup than the skill — the model reads one reference
file instead of having sections routed to it — but it works today on any account,
and the safety rules, the assessment and the output format are the same.

## Keeping the plan alive

After a plan is generated, the skill outputs three tracking files:

| File | What it holds |
|---|---|
| `training-log.md` | your sessions as you report them |
| `health-flags.md` | pain, complaints and warning signs over time |
| `current-plan.md` | the short form: phase, paces, HR zones |

Save all three into a ChatGPT Project and run follow-up chats inside it. Then the
skill reads them, recognizes the running plan and goes into update mode instead of
starting over.

Without a project there is no memory between chats: you get a fresh plan, not an
adapted one. If you prefer to work without a project, paste the contents of
`current-plan.md` and `training-log.md` at the start of each new chat.

## What is in the package

```
tff-training-coach/
├── SKILL.md              assessment, safety triage, planning, update and analysis modes
├── assessment.json       question logic and few-shot examples
├── goals/
│   ├── runner.md         running: intensity distribution, periodization, pacing, HR zones
│   ├── strength.md       strength and hypertrophy: overload, volume, exercise selection
│   └── mixed.md          the interference layer on top of both
├── project-setup/        for accounts without a Skills tab
│   ├── PROJECT-INSTRUCTIONS.md   paste into the project instructions field
│   └── tff-training-reference.md all three goal files in one, plus the disclaimer
├── DEVIATIONS.md         every difference from the Claude edition, with reasons
└── README.md
```

## Requirements and limits

- Adults only. Not for diagnosis, rehabilitation programming, or nutrition plans.
- The skill asks before it plans. If you refuse the health questions, you get a
  general example, not a personal plan — that is deliberate.
- Health data you enter is processed by OpenAI under your account settings. Check
  your privacy settings before the first assessment, especially if you intend to
  upload wearable exports.

## Disclaimer

**Use at your own risk.** The plans are written by an AI and can contain
mistakes. They are general training information for adults and replace neither
medical advice nor a coach. Check with a doctor before you start if you have
complaints or a medical condition, take medication or are pregnant. Stop
immediately if you get chest pain, dizziness, breathlessness or severe pain, and
seek medical help.

This is an instruction set for a language model, not a coach and not a medical
device. Output varies between runs, model versions and contexts.

TheFitFuturist and Sportive Growth Ltd. provide this free of charge and guarantee
neither accuracy nor training results. For intent, gross negligence and injury to
life, body or health, the statutory rules apply, as they do for product liability.
Beyond that, liability is excluded to the extent permitted by law.

## License

© 2026 TheFitFuturist — Sportive Growth Ltd.
[CC BY-NC 4.0](https://creativecommons.org/licenses/by-nc/4.0/) — free for personal
use and adaptation, not for commercial use without permission.
