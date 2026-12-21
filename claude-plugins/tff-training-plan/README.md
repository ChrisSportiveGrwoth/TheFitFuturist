# TheFitFuturist Training Plan

Builds a training plan for running (5k to ultra), strength or both combined. Claude asks about your goal, schedule, training history and health first and writes the plan afterwards. Tell it later how your sessions went and it adjusts the plan.

The plugin contains one skill made of plain text files. It has no scripts, no hooks and no connected services.

## How to use it

Start a new chat and describe what you want. The skill starts on its own.

**1. A new running plan**

> I want to run a half marathon on 11 April. I run three times a week, about 25 km in total. Please make me a training plan.

Claude asks for what is missing, then writes a week-by-week plan with heart-rate zones in bpm, paces, easier weeks and a taper.

**2. Running and strength together**

> I want to get stronger and keep running twice a week. I have four days and a gym.

Claude plans both so that hard leg days and hard runs do not land next to each other.

**3. Check a plan you already have**

> Here is the plan my gym gave me. Does it suit me?

Paste the plan. Claude names strengths, weak spots and gaps, then offers to adjust it or build a new one.

**4. Adjust a running plan**

> I missed two sessions last week because of work. What now?

Claude asks what it needs to know and shows what changes. For this to work in a later chat, save the three summary files it writes (`training-log.md`, `health-flags.md`, `current-plan.md`) in a Claude Project.

## Limits

- This is general training information for adults. It is not medical advice, diagnosis or rehabilitation.
- For warning signs such as chest pain, fainting or a swollen calf, Claude writes no sessions and refers you to a doctor or emergency services.
- It gives no diet plans and no advice on medication.
- Claude can be wrong. Read the plan before you follow it and check that your age, days, target date and complaints are reflected.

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

## Your data

Claude asks for age, current complaints, injury history, regular medication and training data, because the plan depends on them. You can decline any of it and get a less specific plan or none. The plugin sends nothing anywhere, and TheFitFuturist receives none of it. What you type stays in your Claude conversation under your agreement with Anthropic. The three summary files are text in the chat; you decide whether to save them.

## If something does not work

- **The skill does not start:** write "Use the TheFitFuturist training plan skill" in your message and check that the plugin is switched on.
- **Claude starts over instead of updating:** the new chat has no access to the summary files. Open it in the Project where you saved them, or paste them in.

Bugs and questions: [GitHub issues](https://github.com/ChrisSportiveGrwoth/TheFitFuturist/issues) or the [contact form](https://www.thefitfuturist.com/en/contact/).

## License

CC BY-NC 4.0: free for your own training, commercial use by arrangement. © 2026 TheFitFuturist, Sportive Growth Ltd.
