<p align="center">
  <img src="assets/atypical.png" alt="atypical" width="200">
</p>

<h1 align="center">atypical</h1>

<p align="center"><em>Not more creative. Less typical.</em></p>

Ask a model for ideas and you get its most typical answers. Ask it to "be creative" and you get the typical answer to that prompt instead. atypical is a Claude Code skill that takes a different route: it first runs your brief as a plain prompt, treats what comes back as the defaults, and then looks for ideas outside them. You see both side by side and pick.

## Example

Brief: *a name for a habit tracking app for people who hate habit trackers* (Build mode)

| A plain prompt gives you (3 runs) | atypical gives you |
| --- | --- |
| Meh (3/3) | Well Worn |
| Sorta (3/3) | Same Again |
| Streakless (3/3) | Spin Cycle |
| Ugh, Fine (2/3) | Backboard |
| Nag Free (2/3) | Kettle On |

Each card also comes with its concept, how it was made and the most likely reason it fails. Full run: [examples/habit-tracker-name.md](examples/habit-tracker-name.md).

## How it works

A run has five steps. The skill leads you through them, shows where you are, and ends each step with a short numbered menu.

1. **Baseline.** Your brief runs as a plain prompt three times in fresh subagents. Answers that come back every time are the defaults.
2. **Constraints.** The skill restates the brief, lists its constraints with a test for each, and asks you to confirm them and pick a mode.
3. **Ideas.** Four engines (tail, distant domain, contradiction, persona) generate candidates. Each draws a different thinking technique at random, and none of them sees the defaults. Candidates that repeat a default or miss a hard constraint are dropped.
4. **Choice.** You get 5 to 6 idea cards next to the plain answers. You pick, not the model.
5. **Test.** The skill asks a few sharp questions about the idea you picked and records what holds, what was rejected and what is still weak.

The skill talks to you in the language you write your brief in.

## Install

You need [Claude Code](https://code.claude.com). Clone the repo and link the skill into your skills folder:

```bash
git clone https://github.com/mduygu/atypical.git
mkdir -p ~/.claude/skills
ln -s "$(pwd)/atypical/skills/atypical" ~/.claude/skills/atypical
```

Then, in any project:

```
/atypical "a name for a habit tracking app for people who hate habit trackers"
```

The skill only runs when you call it. It does not trigger on its own.

### With the BMad Method

atypical is also a single-skill BMad module (code `atypical`). If you use BMad, install it into the same project as BMad, so BMad can find it, and register it:

```bash
npx skills add mduygu/atypical --skill atypical
```

Then run `/bmad setup atypical` in Claude Code. It asks no setup questions. BMad's help will then suggest `/atypical` when you ask for original ideas, and the test step can hand a picked idea to `bmad-forge-idea` for a deeper test.

## When it helps

It helps most on open briefs: product features, names, side-project ideas, personal decisions. On briefs where the constraints already point to one answer, the plain prompt is often good enough, and the skill shows you that too.

Each run is logged in `.atypical/log.md` in your working folder. A second run on the same brief skips everything you have already seen. In our tests the second round gave different ideas, but the best ones tended to come in the first.

More detail: [docs/usage.md](docs/usage.md). Example: [examples/habit-tracker-name.md](examples/habit-tracker-name.md).

## Limits

- **Cost.** A run starts seven subagents (three for the baseline, four engines). In our tests it took about a minute and cost roughly ten times as much as a plain answer.
- **It has favorites of its own.** atypical gets away from the plain answers, but run it several times on the same brief and some of its own concepts come back. In a small pilot, metaphors like sourdough starters and tides showed up across unrelated briefs. The log helps within one project; across fresh sessions, expect some repetition.
- **It does not judge.** The cards are not ranked. Models are poor judges of originality, so the choice stays with you.

## Status

Version 1.0. The skill has been tested on product, name and technical briefs, in English and Turkish, and as a [BMad Method](https://github.com/bmad-code-org/BMAD-METHOD) module. A benchmark that measures how often models and skills fall back to their defaults, without using a model as the judge, is in progress. There are no benchmark numbers yet.

## Credits

The technique catalog in `skills/atypical/references/techniques.csv` comes from the [BMad Method](https://github.com/bmad-code-org/BMAD-METHOD) (MIT). The test step is adapted from its forge-idea skill.

The approach draws on work showing that aligned models collapse toward typical answers ([Verbalized Sampling](https://arxiv.org/abs/2510.01171)) and that models are unreliable judges of originality ([Si, Yang and Hashimoto](https://arxiv.org/abs/2409.04109)). That is why the skill never ranks ideas for you.

## License

MIT
