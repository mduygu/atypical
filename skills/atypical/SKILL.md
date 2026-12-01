---
name: atypical
description: Generates ideas that are not the model's default answer. Use when the user asks for original, unusual or non-generic ideas, names, product features, game mechanics, story premises or side-project concepts. It first lists the answers a model would most likely give, then generates candidates from four separate engines and lets the user pick.
---

# atypical

Asking a model to "be creative" returns its typical creative answer. This skill
changes the shape of the request instead. It maps the defaults first, generates
from separate engines that never see those defaults, and leaves the final choice
to the user.

## Step 1: Brief, constraints, defaults

Read the brief from the user's message or from $ARGUMENTS.

1. Restate the brief in one sentence.
2. List the hard constraints the brief states. If there are none, derive up to 3
   about the job: what it must do, who it is for, what it must not break. Mark
   them "derived". Write them as jobs, not solutions ("keeps food safe", not
   "has a compressor").
3. Check the constraints in pairs. If two pull against each other, name the
   conflict.
4. Pick a mode and say which one you picked:
   - Explore: the user wants options far from the usual.
   - Build: the user needs something they can ship or use soon.
5. List the 6 to 8 answers you would most likely give to this brief. Tag each:
   - cliche: common only because it is the first thing anyone says.
   - load-bearing: it exists because it solves a constraint. Name the constraint.

Show the user, in one message:

- the brief and the constraints
- "Defaults we escape": the cliches
- "Defaults we keep": the load-bearing ones (in explore mode, call them
  "Defaults we may challenge")
- the mode

If any constraint is derived or two constraints conflict, ask the user to confirm
or correct them, and which ones are hard, then wait. Otherwise continue.

## Step 2: Generate

Run the four engines in references/engines.md: tail, distant domain,
contradiction, persona.

Each engine gets only:

- the brief
- the confirmed constraints and any named conflict
- in build mode, the load-bearing defaults to keep
- its own section of references/engines.md

Never pass the cliche list to an engine. Engines do not judge or rank ideas.

If you can launch subagents, run one subagent per engine, in parallel. If you
cannot, run the engines one after another in this conversation.

Each engine returns 3 candidates in the card format below, without the
"Escapes" line.

## Step 3: Cards and choice

1. Group near-duplicates. Keep one candidate per group word for word and list the
   others under it as "merged". Do not rewrite candidates.
2. Drop a candidate if it is one of the cliche defaults or a close variant.
3. Drop a candidate if it misses a hard constraint. Keep a trade-off only if the
   constraint is not hard or the conflict was named in Step 1.
4. Fill in the "Escapes" line for each remaining card.
5. Show 5 to 6 cards. Every engine with a surviving candidate gets at least one
   card. Name any engine with no survivor in one line under the cards.
6. If nothing survives, show the 2 closest candidates with the constraint they
   miss and ask which constraint to relax. Never return an empty result.

Do not rank the cards or say which one is best. Ask the user to pick 1 to 3.
Then offer:

- Elaborate: explain how a picked idea works physically, economically and in
  people's behavior.
- Hybridize: combine picked ideas, then check the result is not a default again.
- Another round: add any new defaults that showed up to the escape list and run
  Step 2 again.

## Card format

```
### <number>. <Title>
Engine: <tail | distant domain | contradiction | persona>
<The idea in at most 40 words.>
Mechanism: <one sentence on how it works>
Escapes: <the default it avoids>
Constraints: <each constraint: met | trade-off (why) | missed>
Cause of death: <the most likely reason it fails, stated so it can be checked>
```

## Notes

- Any likelihood you estimate is for steering only. Do not show numbers to the
  user as if they were measurements.
- The user picks. Do not choose the best idea for them.
