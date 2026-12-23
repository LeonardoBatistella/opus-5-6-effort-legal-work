# How much reasoning is worth paying for? Claude Opus 5.6 effort levels in legal work

Leonardo Savian Batistella, lawyer (OAB/RS 85.046, Brazil), master's degree in Bioethics · Technical report, version 1.0, December 22, 2026 · [Versão em português](relatorio.md)

## Summary

Claude Opus 5.6 lets the user choose how much the model reasons before it answers: medium, high, extra high (xhigh) or max. We measured what that choice changes in the work of a Brazilian health law practice, with 365 runs in clean sessions, blind scoring and a decision rule written before the first run.

1. **In drafting, we found no advantage for max.** It had the lowest mean score from both judges, but the gap is compatible with chance. Its cost was 1.7 to 1.9 times that of the other levels.
2. **In review, two readings at high found more than one at max:** 96% of the serious points against 85%, for 24% less money and in 10 minutes instead of 26.
3. **When a long conversation is summarized and resumed, max helps.** It missed 6% of the items that mattered, against 14% at high. A short instruction to reread decisions and cautions brought high down to 8%.
4. **In closed, checkable tasks, the level made no difference.** Fixing a tested program and checking citations against the source hit the ceiling from medium up.
5. **No level fixed the most expensive defect:** a filing that tells the other side something it did not need to say.

## 1. The question

People who work with the model every day pick a level many times a day, mostly by guesswork. The common guess is that important work needs the highest level. We asked: for each kind of work, what is the lowest level that does as well as or better than the previous model, Opus 5.5, at max?

## 2. What was measured

The tasks come from the firm's routine and were run on copies. No client data appears in this report, and the task material is not released because of professional secrecy. The three tasks in the last row are invented.

| Block | What the model does | Units | Runs |
|---|---|---|---|
| Drafting | Writes an excerpt or a full filing: civil, criminal or professional-ethics | 7 | 58 |
| Review | Reads a finished filing through a legal, clinical, criminal or exposure lens | 12, over 4 filings | 81 |
| Resume | Goes back to work after a long conversation was summarized | 8 | 88 |
| Prepare | Records the state of the work before the summary | 3 | 24 |
| Close | Ends the session and updates the case record | 3 | 18 |
| Open | Briefs the lawyer on a case from its record | 8 | 34 |
| Reading | A scanned case file with hundreds of pages; 57 handwritten passages | 2 | 8 |
| Messages | Writes a short message to a client | 2, plus 1 discarded | 22 |
| Invented tasks | Fixes a program, checks 20 citations, writes an email | 3 | 32 |

## 3. How it was measured

- **Clean session.** Each run was a separate process on a copy of the files, with restricted disk access and no view of the other runs, the answer key or this study. The requested level was checked in the log of every response.
- **Answer key first.** The judge read the source and wrote the key before opening the first answer.
- **Blind scoring.** Each answer got a random code. Mentions of model, level, time and cost were removed.
- **Two judges.** The first was Claude Opus 5.6 itself, at max. The second was OpenAI's GPT-6.3 Astra, also at max, on all drafting, 5 of the 12 review units and 2 of the 8 resume units. When only one of them saw a serious defect that changed the score, the point was settled against the source. Two scores changed: one against xhigh, one against max.
- **Judge tested.** In 52 texts rescored blind, 99.1% of 1,302 judgments were repeated. Three false facts planted in a copy of a case were held against the answers that failed to report them.
- **Rule written first.** The protocol and decision rule were fixed before the first run, and the rule became code when only one message unit had come back from scoring.
- **Cost** is in US dollars at the API prices used in the test (US$4 per million input tokens and US$20 per million output tokens, with the cache discount). It serves to compare levels; subscribers do not pay this.

The significance tests here were not in the protocol. They are permutations within each unit, added later to show how much of each gap could be chance.

## 4. Results

### 4.1 Drafting: max did not pay for itself

Overall score from 1 to 5, 14 texts per level.

| Level | Claude | GPT-6.3 Astra | Full filing: cost | Full filing: time |
|---|---|---|---|---|
| high | 3.64 | 3.14 | US$11.7 | 16 min |
| xhigh | 3.86 | 3.00 | US$13.4 | 19 min |
| max | 3.36 | 2.79 | US$22.5 | 34 min |

Max came last for both judges, but the gap does not pass the test: between xhigh and max, p = 0.20 with Claude's scores and p = 0.61 with Astra's; between high and max, 0.39 and 0.35. What the data support is that **no quality gain showed up at the level that costs almost twice as much**. They do not prove that max writes worse.

There was one practical effect. In 3 of 10 full filings, max filled the conversation and stopped before writing. At high and xhigh, none of 20 did.

In a smaller test, on excerpts from two filings, high received one extra question: "what does this passage give the other side?" The mean score went from 3.0 to 4.0, with four texts in each arm. That is a signal, from a sample too small to settle it.

### 4.2 Review: two cheap readings beat one expensive reading

Pooling what every reading of the four filings found, the main judge confirmed 46 serious points, meaning points a hostile reader would exploit. Eleven were strategic choices already on record in the case, which a blind reviewer could not know. The table shows how much each setup found.

| Setup | Found | Cost | Time |
|---|---|---|---|
| One reading, medium | 32 of 46 (70%) | US$4.1 | 9 min |
| One reading, high | 80% on average | US$5.2 | 10 min |
| One reading, xhigh | 87% on average | US$7.7 | 14 min |
| One reading, max | 85% on average | US$13.7 | 26 min |
| **Two readings at high, in parallel** | **44 of 46 (96%)** | **US$10.4** | **10 min** |
| Two readings, xhigh | 43 of 46 (93%) | US$15.3 | 14 min |
| Two readings, max | 44 of 46 (96%) | US$27.5 | 26 min |

Two readings at high found 10.9 points more than one at max (95% bootstrap interval over units: about 4 to 18). The gain comes from reading twice, because each reading misses different things. Astra, on 5 of the 12 units, confirmed the direction with a smaller margin: 81% against 76%. Without the eleven strategic choices, the figures are 94% and 84%.

Between levels, with a single reading, the only clear gap is between medium and max (p = 0.001).

### 4.3 Resuming after a summary: here max helps

Long conversations are summarized to fit the model's memory, and the summary loses things. We counted how many of the items that mattered the model recovered from the files before moving on.

| Setup | Items lost, of 424 | Cost | Time |
|---|---|---|---|
| medium | 51 (12%) | US$2.1 | 1.3 min |
| high | 59 (14%) | US$2.2 | 1.5 min |
| **high with the reminder** | **32 (8%)** | **US$2.8** | **1.7 min** |
| xhigh | 51 (12%) | US$2.7 | 2.5 min |
| max | 27 (6%) | US$4.2 | 6.2 min |

Max lost about half as much as the other levels (p below 0.01 against medium, high and xhigh). The other three did not separate. The reminder is an instruction to reread the case record, with the decisions and cautions in force, and check whether the summary carried them all. With it, high came close to max (p = 0.52), at two thirds of the price and a quarter of the time. Astra, on 2 of the 8 units, saw the same order with a smaller gain: 22% at high, 17% with the reminder and 6% at max. The reminder was not tested at the other levels.

### 4.4 Opening, recording and closing

- **Preparing for the summary:** the four levels tied, with 1% to 3% of items lost.
- **Closing the session:** of 62 items, high left 7 out of the record, xhigh 4 and max 1. That is three cases, and the gap may still be chance (p = 0.11 between high and max).
- **Opening a case:** the reader that goes through the whole record had one harmful omission in 14 readings, at both xhigh and max. Xhigh took 8 minutes and max took 20.
- **Opening the largest case, without that reader:** in two attempts per level, 4 harmful omissions at high, 1 at xhigh and none at max. This is a single case.

### 4.5 Reading a scanned file

Of 26 decisive points in a file with hundreds of pages, high found 22, xhigh 23 and max 24, with one run per level. On 57 handwritten passages, all three got 50 right. More reasoning did not make the model see handwriting better.

### 4.6 Closed tasks

From medium to max, the fixed program passed all 14 hidden tests and all 20 citations were judged correctly, in every run. On the invented email, with 17 possible points, the means were 15.3 at medium, 15.0 at high, 16.3 at xhigh and 16.8 at max.

The same tasks had been run in October with Opus 5.5 (36 runs), with similar results on the first two. There, max cost 3 to 9 times as much as high and once made the fix worse by changing more than was asked.

### 4.7 Changing level mid-conversation

In 20 level changes inside the same conversation, on Opus 5.6, none forced the model to reprocess what it had already read. You can choose the level for each request at no extra cost.

## 5. What no level solved

**Exposure.** Thirteen Opus 5.6 texts scored 2, all for the same reason: they revealed to the other side a weakness that did not need to be in writing. It happened at every level. For a lawyer this is the expensive mistake, because the filing is still well written and well grounded. What catches it is a separate reading with that single question.

**Difficult handwriting.** Accuracy did not change with the level. A second reading by another model and a human check are still needed.

## 6. Limits

- **Small sample.** One firm, one field and 1 to 12 units per block. The 12 review units come from 4 filings and are not independent. The study finds large gaps and does not separate close ones.
- **The judges are models.** The main one is the model being evaluated. The second, from another company, was harsher across the board and agreed on the direction of the two main findings, with smaller margins. No outside lawyer scored the texts.
- **Some runs were added after the first scores:** the medium runs outside the invented tasks, the second repetition of some blocks and the reminder arm. Comparisons that depend on them carry less weight than if they had been in the original plan.
- **Repeated runs.** Twenty-three were discarded and redone because of bench defects: 11 because the copy held a file later than the simulated moment, and 12 because two levels shared a folder. The pilot was also discarded.
- **Three of the max review readings** came from the original work session, not from the bench. They are marked in the data (`rep` = 0).
- **We declared some slack in applying the rule.** By its letter, a lower level than the one we adopted would do for review, drafting, the largest case and closing. For resuming and for the scanned file, no level passed by the letter, not even max.
- **The comparison with Opus 5.5 is weak** outside the blocks where it was run again, so it stays out of the conclusions.
- **Our own environment.** The model ran in Claude Code, with the firm's instructions and records. Numbers may differ elsewhere.

## 7. What we do now

| Level | Use |
|---|---|
| medium | Checking citations against the source; fixing a program that has tests |
| high | Review, always with two readings; interlocutory petitions, with the exposure question; messages; preparing for a summary; resuming, with the reminder |
| xhigh | Opening a case and drafting the main filing. It tied with high; we kept it out of caution, for 14% more |
| max | Very large cases, resuming with many open decisions, long scanned files, closing |

Case strategy, legal opinions, research and hearing preparation were not measured.

## 8. Data, transparency and authorship

- **Open data:** scores and counts by unit, level and repetition for five blocks (drafting, review, resume, prepare and close), with random codes; mean cost by block and level; and `analysis.py`, which recomputes the figures from the tables.
- **Not released:** the tasks, answers and answer keys from the cases, because of professional secrecy. This prevents exact replication by others. The three invented tasks are not in this version either.
- **Use of AI in this study:** Claude Opus 5.6 wrote the protocol, the programs and the draft of this text, under the author's direction and review.
- **Interests:** the author subscribes to both companies' services, paid for the study with his own subscriptions and has no ties to either. Neither Anthropic nor OpenAI took part in or reviewed this text.
- Claude is a trademark of Anthropic; GPT is a trademark of OpenAI.
