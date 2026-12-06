# Using atypical

## Running it

```
/atypical "<your brief>"
```

Write the brief the way you would ask a colleague. One clear question works better than a description of a situation. "A name for X" or "ideas to solve Y" is enough. If you have hard limits (budget, data you have, things that must not change), put them in the brief and the skill will use them as constraints.

## The five steps

Every message starts with a line like `Step 3/5 · Ideas`, so you always know where you are.

| Step | What happens | What you do |
| --- | --- | --- |
| 1. Baseline | The brief runs as a plain prompt 3 times | Wait |
| 2. Constraints | Brief, constraints, the concepts behind the plain answers | Confirm, correct, or reply "ok" |
| 3. Ideas | Four engines generate candidates, the cards are shown | Read |
| 4. Choice | A numbered menu | Pick 1 to 3 ideas and an action |
| 5. Test | A few questions about the picked idea | Answer, or say "ok" to the suggested answer |

At any point, type `help` (or the word in your language) to see the steps, where you are and what you can say.

## Modes

- **Explore:** options far from the usual. Use it to discover directions.
- **Build:** something you can ship or use soon. The usual form stays (a product name still looks like a product name), only the content changes.

## Cards

Each card has a title, the engine that made it, its concept, the idea in a few lines, how it was made (including the technique drawn), what it goes beyond, how it does against each constraint, and a cause of death: the most likely reason it fails, stated so you can check it.

The skill does not rank cards or say which is better. Research shows models are poor judges of originality, so the choice is yours.

## After the cards

The menu offers four actions:

1. **Test** the idea you picked (recommended)
2. **Combine** several picked ideas into one
3. **Another round** with new techniques, skipping everything seen so far
4. **Save a page** with both columns side by side, as a single HTML file

## The test

The test starts from the card's cause of death and asks about five questions, one at a time. Each question comes with a suggested answer, so you can reply "ok", reject it or correct it. An invented critic with a name and a short background sharpens the questions.

You can say:

- `only attack`: the skill only lists reasons the idea fails, with no fixes, until you say `stop`.
- `stop`: back to normal questions.

Everything that lands is written to `.atypical/forge-<idea>.md` under four headings: locked, rejected, weak points, open. Points you add yourself are marked as yours. The test ends as hardened (you can act on it), killed, or clarified (you understand it better but there is nothing to act on yet).

If the [BMad Method](https://github.com/bmad-code-org/BMAD-METHOD) is installed, the skill also offers a deeper test with BMad's forge-idea skill.

## Running again

Every run appends a short entry to `.atypical/log.md` in your working folder: the concepts seen, the techniques used, what you picked and how the test ended. The next run reads it and skips concepts you have already seen and techniques already used.

In our tests a second round on the same brief gave clearly different ideas, but the best ones tended to come in the first round. Two rounds is usually enough. If the cards start circling one concept, stop.

## Files it writes

All in `.atypical/` in your working folder:

- `log.md`: memory across runs
- `forge-<idea>.md`: one file per tested idea
- `<idea>.html`: the shareable page, if you asked for one

Add `.atypical/` to your `.gitignore` if you do not want these in your repo.

## Running without a person

For scripts and benchmarks, add `--headless`. The skill asks nothing, uses explore mode unless told otherwise, does not write the log, and ends with one JSON block.
