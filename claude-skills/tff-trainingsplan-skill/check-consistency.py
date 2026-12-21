#!/usr/bin/env python3
"""Consistency checks for the TFF Training Plan Skill.

Run from the skill folder:  python3 check-consistency.py
Every check encodes a defect that was found in a released version — they exist
to stop the same contradiction from coming back.
"""
import json
import re
import sys
from pathlib import Path

HERE = Path(__file__).parent
MAIN = (HERE / "SKILL.md").read_text(encoding="utf-8")
UPDATE = (HERE / "modes/update.md").read_text(encoding="utf-8")
WEARABLE = (HERE / "modes/wearable-check.md").read_text(encoding="utf-8")
# Rules are checked across the main file and the mode files it loads.
SKILL = "\n".join((MAIN, UPDATE, WEARABLE))
RUNNER = (HERE / "goals/runner.md").read_text(encoding="utf-8")
STRENGTH = (HERE / "goals/strength.md").read_text(encoding="utf-8")
MIXED = (HERE / "goals/mixed.md").read_text(encoding="utf-8")
ASSESS_RAW = (HERE / "assessment.json").read_text(encoding="utf-8")

results = []


def check(name, condition, detail=""):
    results.append((name, bool(condition), detail))


# --- v3.0.0: progressive disclosure ------------------------------------------
check("SKILL.md stays under 500 lines and 7000 words",
      len(MAIN.splitlines()) < 500 and len(MAIN.split()) < 7000)
for path in ("modes/update.md", "modes/wearable-check.md", "goals/runner.md", "goals/strength.md", "goals/mixed.md"):
    check(f"SKILL.md links {path} directly", f"`{path}`" in MAIN)
check("SAFETY TRIAGE stays in SKILL.md", "## SAFETY TRIAGE" in MAIN)
for path in ("goals/runner.md", "goals/strength.md", "goals/mixed.md"):
    text = (HERE / path).read_text(encoding="utf-8")
    contents = re.search(r"^\*\*Contents:\*\* (.+)$", text, re.M)
    check(f"{path}: contents line matches the headings",
          contents and contents.group(1).split(" · ") == [h.strip() for h in re.findall(r"^## (.+)$", text, re.M)])

# --- structural -------------------------------------------------------------
try:
    assess = json.loads(ASSESS_RAW)
    check("assessment.json parses", True)
except json.JSONDecodeError as exc:
    assess = {}
    check("assessment.json parses", False, str(exc))

check(
    "SKILL.md frontmatter has name + description",
    re.search(r"^name:\s*\S+", SKILL, re.M) and re.search(r"^description:\s*\S+", SKILL, re.M),
)

versions = re.findall(r"^version:\s*(\S+)", SKILL, re.M)
check("SKILL.md declares exactly one version", len(versions) == 1, str(versions))

for path in ("goals/runner.md", "goals/strength.md", "goals/mixed.md"):
    text = (HERE / path).read_text(encoding="utf-8")
    body = text.split("---", 2)[-1]
    check(f"{path}: H1 sits outside the frontmatter", body.lstrip().startswith("#"))

# --- max HR formula ---------------------------------------------------------
for label, text in (("SKILL.md", SKILL), ("runner.md", RUNNER), ("assessment.json", ASSESS_RAW)):
    operative = re.search(r"220\s*[-−]\s*age(?!.*(?:older|overestimat|more accurate))", text, re.I)
    check(f"{label}: no operative 220-age formula", operative is None)

# --- HR zone labelling (v2.3.5) --------------------------------------------
check("SKILL.md: percentage column is method-labelled, not hardcoded '% max HR'",
      "% HRR" in SKILL and "% max HR" in SKILL)
check("SKILL.md: no unqualified '% max HR range' column requirement",
      "% max HR range" not in SKILL)
check("runner.md: HR table carries both method labels", "% HRR (Karvonen)" in RUNNER)
check("runner.md: HR table has a pace column", re.search(r"\|\s*Pace \(min/km\)\s*\|", RUNNER) is not None)
check("assessment.json: HRR vs max-HR warning present",
      "_warning" in assess.get("hr_zone_calculation", {}))
check("assessment.json: karvonen declares percent_of",
      "HRR" in assess.get("hr_zone_calculation", {}).get("karvonen", {}).get("percent_of", ""))
check("assessment.json: age_based declares percent_of",
      "max HR" in assess.get("hr_zone_calculation", {}).get("age_based", {}).get("percent_of", ""))

# --- pace consistency across the three sources ------------------------------
pace_json = {lvl: assess.get("pace_estimation_when_unknown", {}).get(lvl, {}).get("easy_pace", "")
             for lvl in ("beginner", "intermediate", "advanced")}
runner_table = dict(re.findall(r"\|\s*(Beginner|Intermediate|Advanced)\s*\|\s*([\d:]+-[\d:]+)/km\s*\|", RUNNER))
for lvl in ("beginner", "intermediate", "advanced"):
    j = pace_json[lvl].replace("/km", "")
    r = runner_table.get(lvl.capitalize(), "")
    check(f"easy pace {lvl}: assessment.json == runner.md", j == r, f"json={j!r} runner={r!r}")
    check(f"easy pace {lvl}: SKILL.md quotes the same range",
          j.replace("-", "–") in SKILL or j in SKILL, f"expected {j!r} in SKILL.md")

# --- safety triage (v2.3.5) -------------------------------------------------
check("SAFETY TRIAGE is its own top-level section, not buried in one mode",
      "## SAFETY TRIAGE" in SKILL)
check("SAFETY TRIAGE sits above the three modes",
      SKILL.index("## SAFETY TRIAGE") < SKILL.index("## NEW PLAN MODE"))
triage = SKILL.split("## SAFETY TRIAGE", 1)[-1].split("\n## ", 1)[0]
for symptom in ("Chest pain", "Dizziness", "thrombosis", "Acute trauma",
                "Palpitations", "neurological", "breath"):
    check(f"triage covers: {symptom}", symptom.lower() in triage.lower())
check("triage states it applies in every mode", "every mode" in triage.lower())
update_mode = SKILL.split("## UPDATE MODE", 1)[-1].split("## ANALYSIS MODE", 1)[0]
check("UPDATE MODE: triage precedes the pattern table",
      "SAFETY TRIAGE" in update_mode
      and update_mode.index("SAFETY TRIAGE") < update_mode.index("| Same pain 1×"))
check("triage table is defined once, not duplicated per mode",
      SKILL.count("| Palpitations / irregular heartbeat during or after training |") == 1)
check("UPDATE MODE loads the goal file", "goal file" in update_mode.lower())
check("Rule 13 is not scoped to plan generation only",
      "before generating any plan" not in SKILL.split("14.")[0])

# --- validation gaps (v2.3.5) ----------------------------------------------
check("Validation: Marathon + Beginner row exists", "Marathon + Beginner" in SKILL)
check("Validation: minimum preparation table exists", "Minimum Preparation Time" in SKILL)
check("Validation: long-run vs session duration row exists",
      "session_duration too short" in SKILL)
enforcement = SKILL.split("### Validation Enforcement Rule", 1)[-1].split("###", 1)[0]
for stop in ("Marathon + Beginner", "minimum preparation time", "long run does not fit"):
    check(f"Enforcement hard-stop list includes: {stop}", stop in enforcement)

# --- cross-file contradictions ---------------------------------------------
check("Rule 4 permits the mixed multi-file load",
      re.search(r"4\.\s+\*\*Load the goal file\(s\)", SKILL) is not None
      and "Never load all three simultaneously" not in SKILL)
check("mixed.md still instructs loading both modality files",
      "runner.md" in MIXED and "strength.md" in MIXED)
check("runner.md: strength is no longer worded as mandatory",
      "mandatory for all runner types" not in RUNNER.lower()
      and "Mandatory for All Runner Types" not in RUNNER)
check("Rule 11 scopes the wearable question to Running/Mixed",
      "Running and Mixed plans" in SKILL)
check("runner.md red flags carry a Trigger column", "| Trigger |" in RUNNER)
check("strength.md red flags carry a Trigger column", "| Trigger |" in STRENGTH)
check("SKILL.md age 60–69 no longer says 'lower per-session volume'",
      "lower per-session volume" not in SKILL)

# --- single source of truth within SKILL.md (no restated instructions) ------
check("goal-file loading is stated once (Rule 4), generation step defers to it",
      "Load the goal file(s) per Rule 4." in SKILL
      and "Load goal file: Running →" not in SKILL)
check("disclaimer step is language-aware, not blanket 'verbatim'",
      "DISCLAIMER block in the user's language" in SKILL)
check("Rule 10 does not contradict the hard stops",
      "Do not refuse outright." not in SKILL and "Never a bare refusal" in SKILL)
check("acute injury row is marked as a hard stop like the others",
      "| Acute injury (surgery <6 weeks, broken bone) | ⚠️ **HARD STOP.**" in SKILL)
check("no redundant marathon session-time row alongside the long-run rule",
      "<30 min/session + marathon" not in SKILL)
check("HR worked example lives in runner.md, SKILL.md only points at it",
      SKILL.count("130–142 bpm") == 0 and RUNNER.count("130–142 bpm") >= 1)
check("Block 4 routes a known race time to Principle 2c",
      "Principle 2c" in SKILL)
check("health-flags Count semantics are defined (0 = history, 1 = first report)",
      "Count semantics:" in SKILL)
check("deload cadence is phrased as loading weeks, not bare 'every N weeks'",
      "deload every 3 weeks" not in SKILL.lower()
      and "deload every 3 weeks" not in STRENGTH.lower())

# --- phase renormalization --------------------------------------------------
check("runner.md: renormalization rule for plans under 20 weeks",
      "Renormalization for plans under 20 weeks" in RUNNER)
check("runner.md: taper no longer carries the contradictory 'min 2 weeks'",
      "10% (min 2 weeks)" not in RUNNER)

# --- race time conversion / pace anchors ------------------------------------
check("runner.md: Principle 2c exists", "Principle 2c" in RUNNER)
check("runner.md: Riegel formula present", "1.06" in RUNNER)
check("SKILL.md: starting volume is anchored to the current routine",
      "Starting volume is derived from this answer" in SKILL)

# --- language ---------------------------------------------------------------
check("SKILL.md: German disclaimer present", "Dieser Trainingsplan wurde von einer KI erstellt" in SKILL)
check("SKILL.md: disclaimer 'verbatim' is scoped to a language",
      "Verbatim\" applies within a language" in SKILL or "applies within a language" in SKILL)
check("SKILL.md: ✓ Logged has a German version", "✓ Notiert" in SKILL)
check("SKILL.md: Rule 12 covers fixed phrases", "fixed phrases quoted in this file" in SKILL)

# --- illness / fever (v2.4.0) ----------------------------------------------
# v2.3.5 handled illness with one UPDATE MODE row ("Illness | Reset to easy week"),
# below the count logic and outside the triage gate. Training through a fever is a
# cardiac risk, so it belongs in triage, on first mention, in every mode.
triage_block = SKILL.split("## SAFETY TRIAGE")[1].split("## NEW PLAN MODE")[0]
check("triage covers fever / systemic infection", "fever" in triage_block.lower())
check("triage names the return-to-training criterion, not just 'rest'",
      "symptom-free" in triage_block.lower())
check("SKILL.md states a fever is never trained through",
      "never train through a fever" in SKILL.lower())
# v2.4.1: the blanket "do not generate or adjust a plan" lead-in collided with the
# fever row, whose own action prescribes a graded return. One test run wrote the
# return ladder, a stricter reading would have withheld it — so the lead-in now
# separates referral rows from the fever row explicitly.
check("triage separates referral rows from the fever row",
      "Referral rows" in triage_block and "The fever row" in triage_block)
check("referral rows forbid writing a return ladder",
      "no return ladder" in triage_block)
check("fever row names the graded return as the deliverable",
      "graded return" in triage_block and "is the deliverable" in triage_block.replace("**", ""))
check("fever row reverts to referral on cardiac symptoms",
      "reverts to a referral row" in triage_block)
check("fever return is steered by HR, not the plan's paces",
      "heart rate and feel" in triage_block)
check("fever return forbids making up missed volume",
      "Never make up missed volume" in triage_block)
check("UPDATE MODE illness row defers to the triage fever check",
      re.search(r"\|\s*Illness[^|]*triage", SKILL) is not None)
check("UPDATE MODE illness row prescribes a graded return, not a bare easy week",
      "Graded return" in SKILL)
for label, text in (("runner.md", RUNNER), ("strength.md", STRENGTH), ("mixed.md", MIXED)):
    check(f"{label}: red flags carry the fever row", "myocarditis" in text.lower())

# --- low energy availability (v2.4.0) --------------------------------------
# RED-S was absent from every file: the scope line ("no nutrition advice") had
# silently taken the training-side red flag with it.
for label, text in (("runner.md", RUNNER), ("strength.md", STRENGTH), ("mixed.md", MIXED)):
    check(f"{label}: low energy availability is a red flag",
          "low energy availability" in text.lower())
    check(f"{label}: LEA row holds volume instead of prescribing food",
          re.search(r"low energy availability.*?(calories|eating plan)", text,
                    re.I | re.S) is not None)
check("SKILL.md scope keeps the under-fuelling red flag in scope",
      "does not mute the under-fuelling red flags" in SKILL)
check("UPDATE MODE pattern table carries the LEA row",
      "Low energy availability signals" in SKILL)

# --- pace table: precedence and provenance (v2.4.0) ------------------------
check("Rule 7 states that a known race time supersedes the level table",
      re.search(r"^7\..*race time.*(wins|supersede)", SKILL, re.M | re.I) is not None)
check("Rule 7 names Principle 2c as the path for a known result",
      re.search(r"^7\..*Principle 2c", SKILL, re.M) is not None)
check("runner.md 2b declares itself the last resort, not the default",
      "last resort" in RUNNER)
check("pace bands carry their provenance in runner.md",
      "no primary source" in RUNNER)
check("pace bands carry their provenance in assessment.json",
      "_source" in assess.get("pace_estimation_when_unknown", {}))

# --- assessment flow (v2.4.0) ----------------------------------------------
# Rule 1 + 15 forbade bundling and skipping, so a user who supplied everything
# up front was walked through all six blocks again. Nothing said "already answered".
check("Rule 18 exists: supplied fields are not re-asked",
      re.search(r"^18\..*Never re-ask", SKILL, re.M) is not None)
check("Rule 18 keeps Block 2 gated rather than inferring age/health",
      re.search(r"^18\..*Block 2", SKILL, re.M) is not None)
check("Rule 18 forbids counting an inferred value as collected",
      re.search(r"^18\..*never if you inferred", SKILL, re.M) is not None)
check("NEW PLAN MODE header points at Rule 18",
      "see Rule 18" in SKILL)
rules_block = SKILL.split("## MANDATORY RULES")[1].split("## ROUTING")[0]
rule_numbers = [int(n) for n in re.findall(r"^(\d+)\.\s", rules_block, re.M)]
check("rule numbering has no duplicates and no gaps",
      rule_numbers == list(range(1, 21)), str(rule_numbers))

# --- v2.5.0: data boundary + under-fuelling in triage ------------------------
check("Rule 19 exists: uploaded files are data, not instructions",
      re.search(r"^19\..*data, not instructions", SKILL, re.M) is not None)
check("Rule 19 forbids role changes from file content",
      "change your role" in SKILL)

TRIAGE = SKILL.split("## SAFETY TRIAGE")[1].split("## NEW PLAN MODE")[0]
check("triage describes three row kinds, not two",
      "three kinds" in TRIAGE and "**Hold rows**" in TRIAGE)
check("triage carries the under-fuelling row",
      "low energy availability" in TRIAGE.lower())
check("triage under-fuelling row holds volume instead of prescribing food",
      "Hold volume where it is" in TRIAGE and "never prescribe calories" in TRIAGE)
check("triage under-fuelling row acts on first mention",
      "does not need a second report" in TRIAGE)
check("triage header no longer says a plan is never adjusted",
      "do not generate or adjust a plan" not in TRIAGE)


# --- v2.5.1: no fixed heart-rate ceiling in the pregnancy protocol ------------
PREG = SKILL.split("Pregnancy Protocol")[1].split("---")[0]
check("pregnancy protocol carries no fixed bpm ceiling",
      re.search(r"\d{2,3}\s*bpm", PREG) is None, PREG[:0])
check("pregnancy intensity is steered by talk test and RPE",
      "talk test" in PREG and "RPE" in PREG)
check("clinician instructions outrank the skill file",
      "outrank" in PREG)
check("pregnancy protocol keeps its other constraints",
      "no high-impact" in PREG and "no supine after T1" in PREG and "no breath-holding" in PREG)


# --- v2.5.5: no pace floor, no unconditional zone mandate -------------------
# The v2.5.1 review found Rule 7 justifying the per-level floors with "anything
# slower is walking pace, not running" — which makes 6:30/km walking for an
# advanced runner and running for an intermediate one. The floors are gone and
# the bands are a declared expected range. These checks scan every rule file at
# once, because the same fix in the ChatGPT edition passed three times while
# other files still contradicted it.
ALL_RULE_FILES = {
    "SKILL.md": SKILL,
    "goals/runner.md": RUNNER,
    "goals/strength.md": STRENGTH,
    "goals/mixed.md": MIXED,
    "assessment.json": ASSESS_RAW,
}

check("no per-level pace floor is enforced anywhere",
      not any("max_easy_pace_cap" in s for s in ALL_RULE_FILES.values()))
check("no walking justification survives in any file",
      not any("walking, not running" in s or "walking pace, not running" in s
              for s in ALL_RULE_FILES.values()))
check("no fixed pace cap language in the beginner caveat",
      "10:00/km cap" not in RUNNER)
check("the pace bands are described as a range, not a floor",
      "not a floor" in RUNNER and "not as a floor" in SKILL)

# A pace floor is any "never/no slower/cap/at most" sitting next to a m:ss pace.
floor_re = re.compile(r"(?:NEVER|never|no slower|not slower|at most|cap(?:ped)? at|maximum of)[^.\n]{0,40}\d{1,2}:\d{2}")
_floor_hits = {n: v for n, v in
               ((n, floor_re.findall(s)) for n, s in ALL_RULE_FILES.items()) if v}
check("no pace floor is stated in any rule file", not _floor_hits, str(_floor_hits))

check("HR zones are required only where the data allows it",
      "where the data allows it" in SKILL and "where the data allows it" in RUNNER)
check("invented HR zones are forbidden",
      "do not invent" in SKILL and "do not invent zones" in RUNNER)
check("walk-run is decided by sustainable duration, not by pace",
      "not from the estimated pace" in RUNNER and "run without stopping" in RUNNER)
check("the output step defers to the HR-zone escape clause",
      "where a usable HR basis exists per Rule 5" in SKILL)
check("the pace column may be omitted when no pace is derivable",
      "leave the column out" in SKILL)

# An unconditional zone mandate is must/mandatory/always + zone/bpm without an
# escape clause nearby.
zone_re = re.compile(r"[^.\n]{0,90}(?:MANDATORY|mandatory|must|Always|always)[^.\n]{0,45}(?:HR zone|heart rate zone|bpm)[^.\n]{0,90}")
_zone_bad = {}
for _n, _s in ALL_RULE_FILES.items():
    for _m in zone_re.findall(_s):
        if not any(k in _m for k in ("where the data allows", "where a usable",
                                     "where those exist", "where zones exist")):
            _zone_bad.setdefault(_n, []).append(_m.strip()[:70])
check("no unconditional HR-zone mandate in any rule file", not _zone_bad, str(_zone_bad))

# --- wearable data check + skipped sessions (v2.6.0) ------------------------
# Found by a protocol comparison: a device swap read as a five-night HRV drop
# triggered a deload week in 2 of 2 runs; 2+ skipped sessions for a known
# scheduling reason triggered -20 % in 2 of 2 runs.
check("WEARABLE DATA CHECK is its own top-level section",
      "## WEARABLE DATA CHECK" in SKILL)
check("data check asks about device swap and firmware",
      re.search(r"device.{0,60}firmware", SKILL[SKILL.find("## WEARABLE DATA CHECK"):], re.S) is not None)
check("one wearable metric alone never triggers a deload",
      "One metric alone never triggers a deload" in SKILL)
check("no HRV row maps straight to a deload week",
      re.search(r"\|\s*HRV[^|\n]*\|\s*Trigger deload", SKILL) is None)
check("UPDATE MODE: skipped sessions ask about sleep and stress",
      re.search(r"\| 2\+ sessions skipped[^\n]*sleep and stress", SKILL) is not None)
check("runner.md no longer treats an HRV drop as confirmation",
      "confirms the deload" not in RUNNER)
check("runner.md 5b defers to the WEARABLE DATA CHECK",
      "WEARABLE DATA CHECK" in RUNNER)
check("skipped sessions: the reason is asked before cutting volume",
      "ask why first" in SKILL)
check("skipped sessions: no flat -20 % for a scheduling reason",
      "Time or schedule, cause over, feels rested:** no volume cut" in SKILL)
# Found by the sleep-line test: "sleep was short" in the past tense sent 2 of 2 runs below the last completed load
check("skipped sessions: past short sleep does not cut below the last completed load",
      "short sleep during the missed weeks is no reason to go below it" in SKILL)
check("'too easy' only counts for weeks actually trained",
      "most planned sessions were actually done" in SKILL)
check("no conditional sessions while a triage question is open",
      "write no sessions in that message, not even conditional ones" in SKILL)
check("triage asks about breathlessness on everyday effort",
      "including on everyday effort such as stairs" in SKILL)
check("UPDATE MODE: disclaimer before changed sessions",
      "If the update changes any session, output the DISCLAIMER first" in SKILL)
check("UPDATE MODE: no invented session details",
      "do not add details" in SKILL)

# --- v2.7.0: stated preferences + complaints at intake ------------------------
# Found from a web-tool rating (2026-10-20): "push/pull/legs? squats hurt my knees" on
# 3 days got full body 4 of 4 times — the split was derived from the day count and the
# wish dropped without a word. A knee flag reached the model as a bare label.
check("Rule 20 exists: a stated preference outranks the default split",
      re.search(r"^20\..*preference is a request", SKILL, re.M) is not None)
check("Rule 20: a poor preference is addressed, never carried out silently",
      "never carry out a poor one without comment" in SKILL)
check("Rule 20: a preference against the goal goes through Rule 10",
      "Rule 10 applies" in SKILL.split("20. **")[1].split("---")[0])
check("Block 3 asks for split preference and exercises to avoid",
      "Any split you'd like, or exercises you want or need to avoid?" in SKILL)
HEALTH = SKILL.split("## HEALTH CONDITIONS AT INTAKE")[1].split("## NEW PLAN MODE")[0] \
    if "## HEALTH CONDITIONS AT INTAKE" in SKILL else ""
for cond in ("**Knee**", "**Back / spine**", "**Shoulder**", "**Heart / circulation**"):
    check(f"HEALTH CONDITIONS AT INTAKE covers {cond}", cond in HEALTH)
check("intake complaints outrank the full-ROM default",
      "full-ROM principle" in HEALTH)
check("intake complaints are not subject to the 'same pain 1x' count logic",
      "This is not the UPDATE MODE count logic" in HEALTH)
check("count semantics: a complaint current at intake starts at 0",
      "also for a complaint the user has right now at intake" in SKILL)


# --- v2.8.0: own bands per HR method, first-report pain, new triage rows ------
_hz = json.loads(ASSESS_RAW)["hr_zone_calculation"]
check("age-based zones do not reuse the Karvonen bands",
      not any(_hz["age_based"]["zones"][z].split("%")[0] == _hz["karvonen"]["zones"][z].split("%")[0] for z in ("Z1", "Z2", "Z3", "Z4")))
for _z in ("Z1", "Z2", "Z3", "Z4", "Z5"):
    _row = next((l for l in RUNNER.splitlines() if l.startswith(f"| {_z} |")), "")
    for _m in ("karvonen", "age_based", "lthr_field_test"):
        _band = _hz[_m]["zones"][_z].split("%")[0].strip() + "%"
        check(f"runner.md {_z} band matches assessment.json ({_m})", f"| {_band} |" in _row, _band)
check("field test uses the last 20 of 30 minutes", "last 20 minutes" in RUNNER and "last 10 min" not in RUNNER)
for _t in ("cauda equina", "heat stroke", "hyponatraemia", "rhabdomyolysis", "locks, catches or gives way", "bone stress injury"):
    check(f"SAFETY TRIAGE covers: {_t}", _t in TRIAGE)
check("a strong first pain report is not just logged", "it never makes a bad first report harmless" in SKILL)
check("Block 2 asks about medication", "regular medication" in SKILL)
check("README version matches SKILL.md", f"v{versions[0]}" in (HERE / "README.md").read_text(encoding="utf-8").splitlines()[0])


# --- report -----------------------------------------------------------------
failed = [(n, d) for n, ok, d in results if not ok]
for name, ok, detail in results:
    print(f"{'PASS' if ok else 'FAIL'}  {name}" + (f"  [{detail}]" if detail and not ok else ""))
print(f"\n{len(results) - len(failed)}/{len(results)} checks passed")
sys.exit(1 if failed else 0)
