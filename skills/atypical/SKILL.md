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
the guided flow below.

## Language

Detect the language of the user's brief and use it for everything the user
sees: step names, mode names, menus, card field names, tables and the log
entries. Translate the labels in this file; do not show English labels to a
user who wrote in another language. Keep the brief's own wording when you quote
it. If the user switches language, switch with them.

Subagents (baseline and engines) get their instructions in English, with the
brief word for word, and are told to answer in the brief's language.

## The guided flow

The user may not know how this skill works. Lead them through five steps and
show where they are. Start every message you send to the user with a one-line
location marker in their language, for example:

`Step 2/5 · Constraints` (Turkish: `Adım 2/5 · Kısıtlar`)

The five steps the user sees:

1. Baseline: what a plain prompt gives
2. Constraints: brief, constraints, mode
3. Ideas: the cards
4. Choice: the user picks
5. Test: pressure-test the picked idea

The marker is the first line of every message to the user, with no
exception: before a table, before a question, before cards. It is the rule most
often skipped, so check it before you send each message.

During the test, if the user turned on "only attack", add it to the marker
(Turkish: `Adım 5/5 · Test · sadece saldır`) until they stop it.

Your first message comes before the baseline runs, so the user is not left
waiting in silence. It has the marker `Step 1/5 · Baseline`, the five-step map
in one short line per step, and one line saying the plain prompt is running 3
times. After that, show only the marker.

### Menus

At the end of every step that waits for the user, show a numbered menu in plain
language. Put the option you recommend first and mark it as recommended. Each
option is one line saying what will happen, not the name of an internal step.
The user can answer with a number or in their own words; accept both.

Introduce a free-text command only at the moment it becomes useful, in one line
(for example, during the test: "You can say 'only attack' at any time.").

### Help

If the user writes "help" (or the word in their language, such as "yardım"),
show the five steps, mark the current one, list what they can say at this point,
and then repeat the current menu. Do not restart the run.

### Modes

Name the two modes in the user's language with one line each:

- Explore: options far from the usual. Good for discovering directions.
- Build: something they can ship or use soon. The usual form stays, the
  content changes.

## Step 0: Log (silent)

Read .atypical/log.md in the working directory if it exists. Note the concepts
earlier runs already produced for a similar brief, and the critic names used in
earlier tests. Treat those concepts like cliche concepts in Step 4: the user has
already seen them.

Count earlier runs of the same or a very similar brief. If this is the third run
or later, tell the user in one line that later rounds usually add variety rather
than better ideas, and that the best ideas tend to come in the first round.

## Step 1: Baseline (user step 1)

First send the opening message described under "The guided flow". Then run
the brief as a plain prompt 3 times, each in a fresh subagent. Give each
subagent only this, with the user's brief word for word:

> Give me 5 ideas for: <brief>

For a name, use "Give me 5 names for: <brief>". Add nothing else: no constraints,
no mention of this skill, no request to be original or creative.

If you cannot launch subagents, write one plain answer to that prompt yourself
before doing anything else, and say that the baseline is a single run.

Collect the answers. Merge ones that are the same idea and count how many runs
gave each one. Count only results you have actually received.

## Step 2: Brief, constraints, defaults (user step 2)

1. Restate the brief in one sentence.
2. Classify the brief as one kind: product (a feature, product or service),
   name, personal (the user's own life, habits or choices), technical (a system,
   architecture or engineering problem), or other. Step 3 uses this.
3. If the brief is about a project in the working directory, look at the
   relevant files before writing constraints. Check what data, interfaces and
   limits really exist instead of asking the user or trusting a label. Read only
   what you need. Facts from earlier tests in the log (such as which data
   fields exist) count too.
4. List the hard constraints the brief states. If there are none, derive up to 3
   about the job: what it must do, who it is for, what it must not break. Mark
   them "derived". Write them as jobs, not solutions.
5. For each constraint, write a test that says when it is met, when it is a
   trade-off and when it is missed. All three cases, every time. Every check
   in Step 4 uses these tests and nothing else.
6. Check the constraints in pairs. If two pull against each other, name the
   conflict.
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
- a numbered menu with the open questions: the mode (unless the brief settles
  it), and if any constraint is derived or two conflict, whether the
  constraints are right and which ones are hard. Give your recommended answer
  for each so the user can reply "ok".

Then wait. If the brief already settles all of these, continue.

Baseline answers are not bad ideas. They are what the user gets without this
skill. The rest of the work is about what lies outside them.

## Step 3: Generate (user step 3)

Draw one technique per engine, passing the brief kind from Step 2:

```
python3 <this skill's folder>/scripts/draw.py --log .atypical/log.md --kind <kind>
```

If you cannot run it, pick one technique per engine from
references/techniques.csv yourself, avoiding any named in the log and any whose
good_for is only "personal" unless the brief is personal.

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

Send the user one short message when the engines start, naming each engine
and its technique. Then stay quiet until all of them have returned: no message
for each engine that finishes. Do not start Step 4 or show any card while an
engine is still running.

## Step 4: Cards and choice (user steps 3 and 4)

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
7. Show 5 to 6 cards that cover at least 3 different concepts. Cards that
   depend on the same input (for example all need the user to have written
   notes) or share the same cause of death count as one concept for this rule,
   even if their labels differ. Every engine with a surviving candidate gets at
   least one card. Name any engine with no survivor in one line under the
   cards. If fewer than 3 concepts survive, say so and suggest another round.
8. Before showing the cards, check the concepts again. Write the concept labels
   of the chosen cards one under another and compare them. If two labels share
   their main idea in different words (for example "measured skill as a gate
   for releases" and "measured skill as a gate for on-call"), they are one
   concept: keep the stronger card and replace the other with a surviving
   candidate from another concept, if there is one. The number of concepts you
   report must match this check, and so must the log.
9. If nothing survives, show the 2 closest candidates with the constraint they
   miss and ask which constraint to relax. Never return an empty result.

End with a short side-by-side table: the baseline answers in one column, the
card titles with their concepts in the other. Do not rank either side or say
which is better.

The cards and the table belong to step 3, so the message that shows them
starts with the step 3 marker. Put the step 4 marker on its own line directly
above the choice menu, in the same message.

Then show the choice menu (user step 4), in the user's language, for example:

```
Step 4/5 · Choice
Pick 1 to 3 ideas from either column by number or name, then:
1. Test the idea you picked: I ask a few sharp questions and record what
   holds (recommended)
2. Combine the ideas you picked into one
3. Another round: new ideas, skipping everything seen so far
4. Save a shareable page with both columns
```

If the user only names a card, treat it as option 1 for that card.

- Option 1 goes to Step 5.
- Option 2: combine the picked ideas, then check the result is not a baseline
  answer again, and show it as a card.
- Option 3: add the concepts that dominated this round to the escape list and
  run Step 3 again with new techniques.
- Option 4: references/keepsake.md.

## Step 5: Test (user step 5)

Load references/forge.md and follow it.

## Log (silent)

Append one entry to .atypical/log.md after Step 4 (create the folder and file if
needed):

```
## <date> <brief in a few words>
Mode: <explore | build>
Kind: <product | name | personal | technical | other>
Baseline concepts: <list>
Card concepts: <list>
Techniques: <engine: technique, ...>
Picked: <titles, or none yet>
```

Update "Picked" and add a "Test:" line with the outcome and the critic name
used when those happen. Keep entries short. Never rewrite earlier entries.
Write the entries in the user's language, but keep technique names exactly as
in the catalog so draw.py can skip them.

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
Concept, Beyond and Constraints in Step 4. Translate the field names into the
user's language.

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
