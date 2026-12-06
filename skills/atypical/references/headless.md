# Headless

Use this only when no person is present: the arguments contain `--headless`, or
another skill or script invoked atypical. Ask nothing and do not wait.

1. Read the brief from the arguments. If constraints or a mode are given, use
   them. Otherwise derive up to 3 constraints as in Step 2 and use explore mode.
   In a conflict, treat the first constraint as hard and the rest as preferred.
   Classify the brief kind as in Step 2 and pass it to draw.py.
   Skip the location markers, menus and help; write card content in the
   brief's language and keep the JSON keys in English.
2. Run Steps 1, 3 and 4 as written, without the questions and without asking
   the user to pick. Do not take shortcuts: the 3 baseline runs and the 4
   engines must each run in their own subagent, exactly as in the guided flow.
   Writing the baseline or the engines yourself would let the engines see the
   defaults, and the run would no longer measure what it claims to.
3. If you cannot launch subagents, stop. Do not fall back to writing the
   baseline or the engines yourself. End with the JSON block below, with
   `"error": "no subagents"` and empty lists.
4. Run draw.py with `--log none`, and do not read or write .atypical/log.md
   unless the caller asks for it, so benchmark runs do not affect each other.
5. Wait until every subagent has returned before writing the JSON block. The
   JSON block is the last thing in your final message, with nothing after it.
   If a late notice from a finished subagent arrives after that, reply only
   with the same JSON block again.

```json
{
  "brief": "...",
  "mode": "explore",
  "kind": "product",
  "error": null,
  "constraints": [{"id": "K1", "text": "...", "test": "...", "hard": true}],
  "baseline": [{"answer": "...", "runs": 3}],
  "baseline_concepts": [{"concept": "...", "tag": "cliche"}],
  "techniques": {"tail": "...", "distant domain": "...", "contradiction": "...", "persona": "..."},
  "cards": [{"title": "...", "engine": "...", "concept": "...", "idea": "...",
             "constraints": {"K1": "met"}, "cause_of_death": "..."}],
  "dropped": [{"title": "...", "reason": "..."}],
  "assumptions": ["..."]
}
```
