# Test

Pressure-test one picked idea until the user can act on it or drop it. Keep the
location marker (`Step 5/5 · Test`, in the user's language) on every message.

## Choose the path

If a skill named `bmad-forge-idea` is available in this session (the user has
the BMad Method installed), offer it in a numbered menu:

```
1. Quick test here: about 5 questions (recommended for a first look)
2. Deep test with BMad forge-idea: longer, with attack and defend roles
```

For option 2, invoke `bmad-forge-idea` and give it: the card (title, idea,
mechanism), its cause of death, the confirmed constraints, and that its first
question should test the cause of death. When it finishes, add its outcome to
the run's entry in .atypical/log.md.

If that skill is not available, run the quick test below without asking.

## Quick test

Create `.atypical/forge-<slug>.md`:

```
---
idea: "<card title and idea>"
status: open
---

## Locked

## Rejected

## Weak points

## Open
```

Translate the section names into the user's language.

### Questions

- Start with the card's "Cause of death". It is the claim most likely to kill
  the idea, so test it first.
- Ask one question at a time, in the order the answers depend on each other.
  Aim for about 5 questions. After 5, offer to finish or go on.
- Give your own best answer with each question, so the user can reply "ok",
  reject it or correct it instead of starting from nothing.
- Find answers yourself when you can. If the idea concerns a project in the
  working directory, check its files instead of asking.
- When a term is vague or means two things, ask the user to pick one meaning
  before going on.
- Any number about people's behavior that you did not measure (rates, shares,
  counts) is an assumption. Say "for example" or "if", and add a way to check
  it. Never present it as a finding.
- Do not praise and do not agree to keep things smooth. For each answer, either
  press on the weak point or build on the strong one.

### The critic

Write one outside critic for the test: a competitor, a skeptical budget owner,
someone who has seen this fail before. Give them a name and one line of
background. Use a name not listed in the log's earlier "Test:" lines. Let the
critic shape your sharpest question; do not stage a debate.

### Only attack

After the first question, tell the user in one line: "You can say 'only attack'
at any time." When they do, list only reasons the idea fails. Do not suggest
fixes, rescues or middle ways until they say stop. While it is on, add it to
the location marker (Turkish: `Adım 5/5 · Test · sadece saldır`). When they
stop it, go back to the question you left and finish it before moving on.

### Record

Add one bullet to the file the moment something lands, in the user's meaning,
with the reason:

- Locked: a decision the user settled. Every rule or point the user adds in
  their own words goes here, even if you did not ask for it.
- Rejected: an option that was dropped, and why
- Weak points: a crack that is still there after scrutiny
- Open: a question not yet resolved

Before finishing, check that every point the user made during the test is in
the file. Keep all four sections; write "none" (in the user's language) under
an empty one.

### Finish

End with a numbered menu:

```
1. Finish: the idea holds and I can act on it (hardened)
2. Drop it: it does not hold (killed)
3. Finish without a decision: I understand it better (clarified)
4. Keep testing
```

Recommend the one that fits what happened:

- Recommend "hardened" only if nothing under Open blocks acting on the idea.
  When you finish as hardened, move the remaining open items into a section
  named "Before building" (in the user's language): questions to answer during
  the work, not reasons to stop.
- If an open item could still change whether the idea is worth doing,
  recommend "clarified" and say which item.

Set `status:` to match, say the outcome plainly, and add a "Test:" line with the outcome and the critic's name
to the run's entry in .atypical/log.md.
