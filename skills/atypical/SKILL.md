---
name: atypical
disable-model-invocation: true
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
   them "derived". Write them as jobs, not solutions.
3. For each constraint, write a one-line test that decides met, trade-off or
   missed. Every check in Step 3 uses these tests and nothing else.
4. Check the constraints in pairs. If two pull against each other, name the
   conflict.
5. Do not guess the mode. Ask the user to choose one, unless the brief already
   says it:
   - Explore: options far from the usual.
   - Build: something they can ship or use soon.
6. Map the defaults on two levels:
   - Answers: the 6 to 8 answers you would most likely give.
   - Concepts: the 2 to 4 ideas underneath those answers. A concept is the
     shared stance, approach or form that several answers rely on, named in a
     few words. Include the usual form of the answer, not only its content.
   Tag every answer and concept:
   - cliche: common only because it is the first thing anyone says.
   - load-bearing: it exists because it solves a constraint. Name the constraint.
   Write load-bearing items as the need they meet ("conveys a chain of
   impact"), never as answer words or example names. Do not put your own new
   ideas in this list.
7. In build mode, the usual form of the answer is load-bearing (for example a
   one-word product name, or a feature that fits the existing product). Escape
   cliche content, not the form. In explore mode the form may change too.

Show the user, in one message:

- the brief, the constraints and their tests
- "Defaults we escape": cliche answers and cliche concepts
- "Defaults we keep": load-bearing ones (in explore mode, call them
  "Defaults we may challenge")
- the mode question, unless the brief already answered it

Ask everything in this one message: the mode, and if any constraint is derived or
two constraints conflict, whether the constraints are right and which ones are
hard. Then wait. If the brief already settles all of these, continue.

## Step 2: Generate

Run the four engines in references/engines.md: tail, distant domain,
contradiction, persona.

Each engine gets only:

- the brief
- the confirmed constraints and any named conflict
- in build mode, the load-bearing needs and the usual form to keep, written as
  needs, not as words
- in a later round, the fields and personas already used
- its own section of references/engines.md

Never pass the cliche answers or cliche concepts to an engine. Engines do not
judge, rank or grade ideas.

If you can launch subagents, run one subagent per engine, in parallel. If you
cannot, run the engines one after another in this conversation.

Wait until every engine has returned. Do not start Step 3 or show any card while
an engine is still running.

## Step 3: Cards and choice

1. Group near-duplicates. Keep one candidate per group word for word and list the
   others under it as "merged". Do not rewrite candidates.
2. Give each candidate a concept label: its underlying stance, approach or form
   in a few words.
3. Drop a candidate if it is a cliche answer, a close variant of one, or an
   instance of a cliche concept.
4. Grade every constraint for every candidate yourself, using the Step 1 tests.
5. Drop a candidate if it misses a hard constraint. Keep a trade-off only if the
   constraint is not hard or the conflict was named in Step 1.
6. Fill in the "Escapes" line for each remaining card.
7. Show 5 to 6 cards that cover at least 3 different concepts. Every engine with
   a surviving candidate gets at least one card. Name any engine with no
   survivor in one line under the cards. If fewer than 3 concepts survive, say
   so and suggest another round.
8. If nothing survives, show the 2 closest candidates with the constraint they
   miss and ask which constraint to relax. Never return an empty result.

Do not rank the cards or say which one is best. Ask the user to pick 1 to 3.
Then offer:

- Elaborate: explain how a picked idea works physically, economically and in
  people's behavior.
- Hybridize: combine picked ideas, then check the result is not a default again.
- Another round: add the concepts that dominated this round to the escape list,
  not only the words, and run Step 2 again.

## Naming briefs

When the brief asks for a name:

- In Step 1, add two constraints unless the user already gave them: it sounds
  like a name for this context, and it is not an existing brand.
- The name should be a word or words the audience already knows. The surprise
  comes from where a familiar word is used, not from a rare or technical word.
  A name that needs its meaning explained fails this.
- In Step 3, if you can search the web, search each surviving name for an
  existing brand or product and drop the ones you find. Say that one search is
  not a trademark check.

## Card format

Engines return the Title, idea, Mechanism and Cause of death lines. You add
Concept, Escapes and Constraints in Step 3.

```
### <number>. <Title>
Engine: <tail | distant domain | contradiction | persona>
Concept: <the underlying stance, approach or form>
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
