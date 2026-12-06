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
   the user to pick.
3. Do not write to .atypical/log.md unless the caller asks for it, so benchmark
   runs do not affect each other.
4. End with one JSON block and nothing after it:

```json
{
  "brief": "...",
  "mode": "explore",
  "kind": "product",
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
