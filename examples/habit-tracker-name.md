# Example: naming a habit tracker for people who hate habit trackers

Brief: `a name for a habit tracking app for people who hate habit trackers`

Mode: Build (a name you could ship). Model: Claude, through Claude Code, in a fresh folder.

## What a plain prompt gives you

atypical first runs the brief as a plain prompt, three times, in fresh subagents. These are the names that came back, with how many runs gave each one:

| Plain prompt | Runs |
| --- | --- |
| Meh | 3/3 |
| Sorta | 3/3 |
| Streakless / No Streaks | 3/3 |
| Fine, Whatever / Ugh, Fine | 2/3 |
| Nudgeless / Nag Free | 2/3 |
| Loosely | 1/3 |
| Eventually | 1/3 |

The concepts underneath them:

- Reluctant shrug: the name sounds like an unwilling user (Meh, Ugh, Fine)
- Naming the feature it drops: a hated feature with "-less" or "No" (Streakless, Nag Free)
- Soft, partial effort: doing part of a habit is fine (Sorta, Loosely, Eventually)

An earlier version of this example, made weeks before with a different version of the skill, got Streakless, Ugh, Fine and Loosely from the plain prompt as well.

## What atypical returned

Four engines generated 12 names without seeing the list above. Seven were dropped: three were versions of "soft, partial effort", and two (Starter, Worn In) turned out to be existing apps in a web search.

| Name | Concept | Engine |
| --- | --- | --- |
| Well Worn | repetition shown as wear | tail |
| Same Again | ordering "the usual" | tail |
| Kettle On | a tiny ritual nobody counts | contradiction |
| Spin Cycle | chores that come round again | persona |
| Backboard | a partner that returns every ball without scoring | distant domain |

Same Again and Kettle On were counted as one concept, because both fail the same way: people may read them as drinks apps.

## Testing the pick

Well Worn was picked and tested. The test starts from the card's cause of death and asks about five questions. An invented critic, an App Store optimisation consultant, sharpened them.

What got settled:

- The name sets the mood and the store subtitle explains the app. The name does not have to work alone.
- The name commits the product to a design: things done often look worn in, things left alone fade, and no number ever appears, not even in settings.
- As a side project, one store search is enough to start. A trademark search waits.

What it found that nobody had raised:

- Day one is empty. A new user has nothing worn in yet, and the payoff takes weeks, longer than this audience usually stays.
- Said aloud, "well, worn" can sound like a tired sigh.

Result: clarified, not hardened. Two quick tests with people who dropped a tracker (the name said aloud, and a mock-up of the empty first screen) could still change whether the name is worth using.

<details>
<summary>Full cards</summary>

#### 1. Well Worn

**Engine:** tail  
**Concept:** repetition shown as wear  
The app never shows numbers. The things you repeat slowly look worn in, like a path through grass or a soft leather strap. Repetition shows up as patina, not a score.  
**Mechanism:** The "What-If-The-World-Changed Card Flip" technique imagined a world where numbers are banned. Repetition could then only show as physical wear.  
**Beyond:** The plain names describe the feature they drop (Streakless). This one names what repetition leaves behind.  
**Constraints:** app name met · not taken met · not tracker-ish met · hints at the job met  
**Cause of death:** People may read it as a clothing, thrift or wellness brand. To check, see whether fewer than half of test users guess "doing things repeatedly" from the name alone.  
**Merged:** Worn In (distant domain and contradiction engines)

#### 2. Same Again

**Engine:** tail  
**Concept:** ordering "the usual"  
Named after the pub phrase for ordering your usual. You tap to say "same again" to yesterday's small things. It works like a barkeep who knows your order, not a coach keeping score.  
**Mechanism:** The "Card Flip" imagined a world with no stored personal data. Memory then belongs to a friendly person, so repetition becomes a casual reorder.  
**Beyond:** The reluctant shrug (Ugh, Fine) becomes the comfort of being a regular.  
**Constraints:** app name met · not taken met · not tracker-ish met · hints at the job met  
**Cause of death:** People may expect an app about drinks or bars. To check, run a 5-second test and see which category people guess.

#### 3. Kettle On

**Engine:** contradiction  
**Concept:** a tiny ritual nobody counts  
The name points to one small ritual nobody tracks: putting the kettle on. Each repeated thing is a kettle moment, low-stakes, warm and unremarkable. It nudges gently and never tallies.  
**Mechanism:** The conflict between hinting at repetition and not sounding like a tracker is solved by scale: the name shows a single tiny act, and the repetition comes through on its own. Lotus Blossom put "daily rituals" at the centre and led to the kitchen.  
**Beyond:** The shrug (Meh) becomes warmth, and "-less" names are replaced by an image.  
**Constraints:** app name met · not taken met · not tracker-ish met · hints at the job trade-off (needs a tagline)  
**Cause of death:** People may read it as a tea or recipe app, or US users may not get it. To check, show the listing to US and UK users without branding.

#### 4. Spin Cycle

**Engine:** persona  
**Concept:** chores that come round again  
Life as laundry. The same loads come round again, you do them when the basket is full, and nobody grades you. Tasks show up as loads in a drum instead of checkboxes.  
**Mechanism:** The persona is a laundromat owner who watches the same regulars come back every week. Random Stimulation linked the word "moon" to the turning drum.  
**Beyond:** Soft effort (Sorta, Eventually) treats repetition as a measure of effort. Here it is just something that comes round, with no morality attached.  
**Constraints:** app name met · not taken met · not tracker-ish met · hints at the job met  
**Cause of death:** People may expect a laundry app, or the name may clash with podcasts or fitness brands called Spin Cycle. To check, search trademarks for the exact phrase.

#### 5. Backboard

**Engine:** distant domain  
**Concept:** a partner that returns every ball without scoring  
Like a practice wall for your life. You do the thing and it sends something back, like a small nudge. It never counts hits or misses. It is just there the next time you show up.  
**Mechanism:** Analogical Thinking with a tennis practice wall: the wall returns every ball and keeps no score. The app is the wall, each repetition is a ball.  
**Beyond:** Nag Free promises something is missing. This name describes something that responds only when you show up.  
**Constraints:** app name met · not taken trade-off (a basketball app uses it) · not tracker-ish met · hints at the job trade-off (needs a tagline)  
**Cause of death:** Most people may think of basketball hoops and miss the idea of repetition. To check, ask five people what it makes them think of.

</details>
