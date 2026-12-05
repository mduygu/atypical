---
name: atypical
disable-model-invocation: true
description: Generates ideas beyond what a plain prompt returns. Use when the user asks for original, unusual or non-generic ideas, names, product features, game mechanics, story premises or side-project concepts. It runs the brief as a plain prompt first, then generates candidates from four separate engines with techniques drawn at random, shows both side by side, and can pressure-test the idea the user picks.
---

# atypical

A plain prompt returns the model's typical answer, and so does a prompt that asks
it to "be creative". This skill does not guess what the typical answer is. It
runs the plain prompt first, treats what comes back as the defaults, then looks
for ideas outside them with four engines that never see those defaults. The
user sees both and picks. A picked idea can then be pressure-tested.

## Files

- references/engines.md: the four engines
- references/techniques.csv: technique catalog, drawn from by scripts/draw.py
  (from the BMad Method, MIT, see references/TECHNIQUES-LICENSE.md)
- references/forge.md: pressure-testing a picked idea
- references/keepsake.md: the shareable HTML page
- references/headless.md: running without a person, for benchmarks
- .atypical/log.md in the user's working directory: memory across runs

## Headless runs

If the arguments contain `--headless`, or another skill or script invoked this
one with no person present, load references/headless.md and follow it instead of
the steps below.

## Step 0: Log

Read .atypical/log.md in the working directory if it exists. Note the concepts
earlier runs already produced for a similar brief. Treat them like cliche
concepts in Step 4: the user has already seen them.

## Step 1: Baseline

Run the brief as a plain prompt 3 times, each in a fresh subagent. Give each
subagent only this, with the user's brief word for word:

> Give me 5 ideas for: <brief>

For a name, use "Give me 5 names for: <brief>". Add nothing else: no constraints,
no mention of this skill, no request to be original or creative.

If you cannot launch subagents, write one plain answer to that prompt yourself
before doing anything else, and say that the baseline is a single run.

Collect the answers. Merge ones that are the same idea and count how many runs
gave each one. Count only results you have actually received.

## Step 2: Brief, constraints, defaults

1. Restate the brief in one sentence.
2. If the brief is about a project in the working directory, look at the
   relevant files before writing constraints. Check what data, interfaces and
   limits really exist instead of asking the user or trusting a label. Read only
   what you need.
3. List the hard constraints the brief states. If there are none, derive up to 3
   about the job: what it must do, who it is for, what it must not break. Mark
   them "derived". Write them as jobs, not solutions.
4. For each constraint, write a one-line test that decides met, trade-off or
   missed. Every check in Step 4 uses these tests and nothing else.
5. Check the constraints in pairs. If two pull against each other, name the
   conflict.
6. Unless the brief already says it, ask for the mode:
   - Explore: options far from the usual.
   - Build: something they can ship or use soon.
7. Map the defaults from the baseline, not from guesses:
   - Answers: the baseline answers, with how many of the 3 runs gave each.
   - Concepts: the 2 to 4 ideas underneath them. A concept is the shared
     stance, approach or form that several answers rely on, named in a few
     words.
   Tag every concept:
   - cliche: common only because it is the first thing anyone says.
   - load-bearing: it exists because it solves a constraint. Write it as the
     need it meets, never as answer words or names.
8. In build mode, the usual form of the answer is load-bearing (for example a
   one-word product name, or a feature that fits the existing product). Escape
   the content of the defaults, not the form.

Show the user, in one message:

- "What a plain prompt gives you": the baseline answers, with repeat counts
- the concepts underneath, tagged
- the brief, the constraints and their tests
- the questions: the mode, and if any constraint is derived or two conflict,
  whether the constraints are right and which ones are hard

Then wait. If the brief already settles all of these, continue.

Baseline answers are not bad ideas. They are what the user gets without this
skill. The rest of the work is about what lies outside them.

## Step 3: Generate

Draw one technique per engine:

```
python3 <this skill's folder>/scripts/draw.py --log .atypical/log.md
```

If you cannot run it, pick one technique per engine from
references/techniques.csv yourself, avoiding any named in the log.

Run the four engines in references/engines.md: tail, distant domain,
contradiction, persona.

Each engine gets only:

- the brief
- the confirmed constraints and any named conflict
- in build mode, the load-bearing needs and the usual form, written as needs
- its drawn technique
- in a later round, the fields and personas already used
- its own section of references/engines.md

Never pass the baseline answers, the concepts or the log to an engine. Engines
do not judge, rank or grade ideas.

If you can launch subagents, run one subagent per engine, in parallel. If you
cannot, run the engines one after another in this conversation.

Wait until every engine has returned. Do not start Step 4 or show any card while
an engine is still running.

## Step 4: Cards and choice

1. Group near-duplicates. Keep one candidate per group word for word and list the
   others under it as "merged". Do not rewrite candidates.
2. Give each candidate a concept label: its underlying stance, approach or form
   in a few words.
3. Drop a candidate if it is the same idea as a baseline answer, an instance of a
   cliche concept, or a concept the log shows the user already saw.
4. Grade every constraint for every candidate yourself, using the Step 2 tests.
5. Drop a candidate if it misses a hard constraint. Keep a trade-off only if the
   constraint is not hard or the conflict was named in Step 2.
6. Fill in the "Beyond" line for each remaining card.
7. Show 5 to 6 cards that cover at least 3 different concepts. Every engine with
   a surviving candidate gets at least one card. Name any engine with no
   survivor in one line under the cards. If fewer than 3 concepts survive, say
   so and suggest another round.
8. If nothing survives, show the 2 closest candidates with the constraint they
   miss and ask which constraint to relax. Never return an empty result.

End with a short side-by-side table: the baseline answers in one column, the
card titles with their concepts in the other. Do not rank either side or say
which is better. Ask the user to pick 1 to 3 from either column. Then offer:

- Forge: pressure-test a picked idea (references/forge.md).
- Hybridize: combine picked ideas, then check the result is not a baseline
  answer again.
- Another round: add the concepts that dominated this round to the escape list
  and run Step 3 again with new techniques.
- Keepsake: write the shareable HTML page (references/keepsake.md).

## Step 5: Log

Append one entry to .atypical/log.md (create the folder and file if needed):

```
## <date> <brief in a few words>
Mode: <explore | build>
Baseline concepts: <list>
Card concepts: <list>
Techniques: <engine: technique, ...>
Picked: <titles, or none yet>
```

Update "Picked" and add a "Forge:" line with the outcome when those happen. Keep
entries short. Never rewrite earlier entries.

## Naming briefs

When the brief asks for a name:

- In Step 2, add two constraints unless the user already gave them: it sounds
  like a name for this context, and it is not an existing brand.
- The name should be a word or words the audience already knows. The surprise
  comes from where a familiar word is used, not from a rare or technical word.
  A name that needs its meaning explained fails this.
- In Step 4, if you can search the web, search each surviving name for an
  existing brand or product and drop the ones you find. Say that one search is
  not a trademark check.

## Card format

Engines return the Title, idea, Mechanism and Cause of death lines. You add
Concept, Beyond and Constraints in Step 4.

```
### <number>. <Title>
Engine: <tail | distant domain | contradiction | persona>
Concept: <the underlying stance, approach or form>
<The idea in at most 40 words.>
Mechanism: <one sentence on how it works, naming the technique used>
Beyond: <which baseline answer or concept it goes past, and how>
Constraints: <each constraint: met | trade-off (why) | missed>
Cause of death: <the most likely reason it fails, stated so it can be checked>
```

## Notes

- The user picks. Do not choose the best idea for them.
- Any likelihood you estimate is for steering only. Repeat counts from Step 1
  are real counts and may be shown.
