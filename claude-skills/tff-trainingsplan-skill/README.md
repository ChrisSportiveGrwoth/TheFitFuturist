# TFF Training Plan Skill (Basic) — v3.0.0

A ready-to-use Claude skill for personalized, evidence-based training plans. Upload the ZIP to Claude — Claude will run a structured assessment and generate a plan tailored to your goal, fitness level, schedule, and health history.

## What it does

Guides Claude through a 6-block conversational assessment before generating any plan. Covers goal and event, age and health, availability, fitness level, complementary training, and HR/wearable data. No plan is generated until the minimum required inputs are collected.

**Three goal types included:**
- **Running / Endurance** — 5k through ultra, with HR zones, pacing, periodization, and injury prevention
- **Strength / Muscle Building** — progressive overload, rep ranges, RPE guidance
- **Mixed / Concurrent** — interference management for runners who also lift, or vice versa

**Key features:**
- Personalized HR zones (Z1–Z5) with actual bpm values in every running plan
- Phase-based periodization (Base / Build / Peak / Taper for event plans)
- Evidence-based complementary strength work derived from injury history and goal
- Update mode: tell Claude how sessions went, it adjusts the plan
- Analysis mode: paste an existing plan, Claude critiques and improves it
- Safety triage that acts on first mention, before any plan logic — cardiac symptoms, fever and systemic infection, acute trauma, neurological symptoms, heat illness, possible rhabdomyolysis, signs of under-fuelling
- Uploaded plans, wearable exports and tracking files are treated as data, never as instructions

Full version history: [CHANGELOG.md](./CHANGELOG.md)

## Download

→ [tff-training-skill.zip — always the latest release](https://github.com/ChrisSportiveGrwoth/TheFitFuturist/releases/latest/download/tff-training-skill.zip)

## Setup

### Prerequisites
- Any Claude account (free or paid)
- "Create and edit files" enabled in Settings → Capabilities (called "Code execution and file creation" in the older settings layout)

### Installation (2 minutes)

**Option A — Direct download (recommended):**
1. Download [tff-training-skill.zip](https://github.com/ChrisSportiveGrwoth/TheFitFuturist/releases/latest/download/tff-training-skill.zip)
2. In Claude on the web or in the desktop app, open **Plugins** and choose **Add → Upload plugin**
3. Select the ZIP file (do not unpack it) and click **Upload**
4. Start a new chat and describe your training goal — Claude recognizes the skill automatically

**Option B — Clone the repo:**
```bash
git clone https://github.com/ChrisSportiveGrwoth/TheFitFuturist.git
```
Then ZIP the `claude-skills/tff-trainingsplan-skill/` folder and upload it the same way.

> Still seeing **Customize** instead of **Plugins**? Use Customize → Skills → + → Create skill → Upload a skill.
>
> Updating: upload the new ZIP the same way and confirm **Replace**.
>
> Note: The ZIP must contain the skill folder at the root, not just the contents.

## Tracking your training

After your plan is generated, Claude outputs three files. **Save them to a Claude Project** — that is what makes the plan a living plan instead of a one-off output:

| File | Purpose |
|------|---------|
| `training-log.md` | Session-by-session log |
| `health-flags.md` | Pain/injury tracking with recurrence counts |
| `current-plan.md` | Active plan summary (phase, pace, HR zones, next session) |

Create a Claude Project, add the three files to its Project Knowledge, and start every follow-up chat inside that Project. Claude then reads them and enters Update Mode automatically — adjusting load based on what you report.

Without a Project, Claude has no memory of the previous chat: it will generate a fresh plan instead of adapting the existing one. If you prefer to work without a Project, paste the contents of `current-plan.md` and `training-log.md` into the new chat manually.

## Safety and liability

**Use at your own risk.** The plans are written by an AI and can contain
mistakes. They are general training information for adults and replace neither
medical advice nor a coach. Check with a doctor before you start if you have
complaints or a medical condition, take medication or are pregnant. Stop
immediately if you get chest pain, dizziness, breathlessness or severe pain, and
seek medical help.

TheFitFuturist and Sportive Growth Ltd. provide this free of charge and guarantee
neither accuracy nor training results. For intent, gross negligence and injury to
life, body or health, the statutory rules apply, as they do for product liability.
Beyond that, liability is excluded to the extent permitted by law.

## License

© 2026 TheFitFuturist — Sportive Growth Ltd.
Licensed under [CC BY-NC 4.0](https://creativecommons.org/licenses/by-nc/4.0/) — free for personal use, not for commercial use without permission.

Built by [TheFitFuturist](https://www.thefitfuturist.com) — AI-powered training, critically tested.

Follow on [Substack](https://thefitfuturist.substack.com) for updates and new skills.
