# Forge

Pressure-test one picked idea until the user can act on it with conviction or
drop it. Adapted from the BMad Method's forge-idea skill.

## Start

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

Start with the card's "Cause of death". It is the claim most likely to kill the
idea, so test it first.

## The questions

- Ask one question at a time, in the order the answers depend on each other.
- Give your own best answer with each question, so the user can accept, reject
  or correct it instead of starting from nothing.
- Find answers yourself when you can. If the idea concerns a project in the
  working directory, check its files instead of asking.
- When a term is vague or means two things, ask the user to pick one meaning
  before going on.
- Do not praise and do not agree to keep things smooth. For each answer, either
  press on the weak point or build on the strong one.
- The user can say "attack this" (only look for failures until they stop it),
  "defend this" (argue for the strongest version) or "switch roles".

## Two voices

Each question is informed by two voices that you write yourself:

- an expert whose field fits the current question
- an outside critic you make up for it, such as a competitor, a skeptical
  budget owner or someone who has seen this fail before; give them a name

Use them to find sharper objections and better defenses, then ask your next
question. Do not let it become a panel debate.

## Record

Add one bullet to the file the moment something lands, in the user's meaning,
with the reason:

- Locked: a decision the user settled
- Rejected: an option that was dropped, and why
- Weak points: a crack that is still there after scrutiny
- Open: a question not yet resolved

## Exits

- Hardened: the idea holds and is specific enough to act on. Cut the Open
  section and anything that does not matter for building it. Set
  `status: hardened`.
- Killed: it does not hold. Say so plainly, put the cause under Rejected, set
  `status: killed`.
- Clarified: the user understands it better but there is nothing to act on.
  Set `status: clarified`.

Add the outcome to the run's entry in .atypical/log.md.
