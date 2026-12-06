<p align="center">
  <img src="assets/atypical.png" alt="atypical" width="200">
</p>

<h1 align="center">atypical</h1>

<p align="center"><em>Not more creative. Less typical.</em></p>

Ask a model for ideas and you get its most typical answers. Ask it to "be creative" and you get the typical answer to that prompt instead. atypical is a Claude Code skill that takes a different route: it first runs your brief as a plain prompt, treats what comes back as the defaults, and then looks for ideas outside them. You see both side by side and pick.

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

## When it helps

It helps most on open briefs: product features, names, side-project ideas, personal decisions. On briefs where the constraints already point to one answer, the plain prompt is often good enough, and the skill shows you that too.

Each run is logged in `.atypical/log.md` in your working folder. A second run on the same brief skips everything you have already seen. In our tests the second round gave different ideas, but the best ones tended to come in the first.

More detail: [docs/usage.md](docs/usage.md). Examples: [examples/](examples/).

## Status

Early. The skill works and has been tested on product and technical briefs, but there are no benchmark numbers yet. A benchmark that measures how much models and skills fall back to their defaults, without using a model as the judge, is in progress.

## Credits

The technique catalog in `skills/atypical/references/techniques.csv` comes from the [BMad Method](https://github.com/bmad-code-org/BMAD-METHOD) (MIT). The test step is adapted from its forge-idea skill.

The approach draws on work showing that aligned models collapse toward typical answers ([Verbalized Sampling](https://arxiv.org/abs/2510.01171)) and that models are unreliable judges of originality ([Si, Yang and Hashimoto](https://arxiv.org/abs/2409.04109)). That is why the skill never ranks ideas for you.

## License

MIT
