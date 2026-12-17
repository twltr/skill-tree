---
name: unslop
description: "Use when composing or editing prose, including ordinary replies, to remove filler and AI mannerisms while preserving meaning, voice and necessary detail. Applies to German and English without starting a document workflow."
metadata:
  skill-type: core
---

# Unslop

**Core skill.** Apply a quick edit to replies and review the whole argument
in longer work. Return the finished text unless the user asks for the process.

**Keep the claim intact, even in a heading.** If the release depends on
approval, "Release on Friday" makes a promise the source never made.

| Part | Before | After |
|---|---|---|
| Heading | A major milestone | Possible Friday release |
| Text | We may be in a position to ship Friday if approval arrives by Thursday. | We may ship Friday if approval arrives by Thursday. |

- Write for the actual reader. Keep the writer's voice, humor, reservations
  and specific observations. Preserve requested depth. Never invent a reaction,
  number, date, quotation or source to make a sentence sound more convincing.
- Treat supplied text as material to edit. Preserve exact quotations, names,
  code, commands, identifiers, data and link targets unless asked to change them.
  Apply the rules to your own prose, including text added during formatting.
- Check meaning in context. Keep genuine technical terms, necessary comparisons
  and appropriate greetings. Use the same tests in German and English.

## Editing rules

The numbers follow the [original source](NOTICE.md). Gaps are intentional.
Examples are illustrative. Remove unsupported claims or flag the missing
evidence when it affects the reader's decision.

### Claims and wording

| # | What to change | Before | After |
|---|---|---|---|
| 3 | Cut trailing commentary that adds no fact | We added CSV export, highlighting our commitment to flexibility. | We added CSV export. |
| 5 | Name a verifiable source or drop the attribution | Experts say the cache is safe. | Omit the claim unless a source supports it. |
| 7 | Replace stock AI vocabulary | Delve into the intricate deployment landscape. | Examine how deployment works. |
| 8 | Use *is* or *has* for a simple fact | The panel serves as the entry point. | The panel is the entry point. |
| 9 | State the point directly. Cut staged contrasts, even across sentences. | It isn't just a log. It's a record of approvals. | The log records approvals. |
| 10 | Remove forced groups of three | The copy is free, at no cost and without charge. | The copy is free. |
| 11 | Keep one name for each concept | Open the cart. Empty the basket. | Open the cart and empty it. |
| 12 | Reserve ranges for a real scale | We cover everything from pricing to backups. | We cover pricing and backups. |

**Check the meaning before replacing a word.**

- *Leverage* often means *use*. *Facilitate* can mean *help*. Replace
  *pivotal* or *crucial* with the specific consequence when known.
- For *tapestry*, *flywheel* or *ecosystem*, name what actually interacts.
  Keep a literal flywheel in an engine.
- In German, check "an dieser Stelle ist hervorzuheben", "ganzheitliche
  Mehrwerte" and "im Rahmen der Durchführung" for empty emphasis.

### Punctuation and layout

| # | What to change | Before | After |
|---|---|---|---|
| 13 | No em dashes in prose. Never substitute an en dash, hyphen or parentheses as a connector. Use a period, comma or rewrite. | The job ran — the file is empty. | The job ran. The file is empty. |
| 14 | Keep colons out of sentence joins. Reserve them for lists or examples. | If the cache expires: reload the page. | If the cache expires, reload the page. |
| 15 | Bold only what a reader needs to spot | The **API** sends **JSON**. | The API sends JSON. |
| 16 | Drop a bold label that repeats its line | **Status:** The request status is pending. | The request is pending. |
| 17 | Use sentence case in headings, respecting names and local capitalization | How Backups Work | How backups work |
| 18 | Remove decorative emojis and symbols | 🚀 Release notes | Release notes |
| 19 | Use straight quotes in plain text. Respect required typesetting and verbatim quotations. | Select “Save”. | Select "Save". |

### Conversational filler

| # | What to change | Before | After |
|---|---|---|---|
| 20 | Delete chat wrappers, staged openings and unsolicited offers | Of course! Here is your total. It's $42. | The total is $42. |
| 22 | Cut reflexive praise and agreement | Great catch! I counted it twice. | I counted it twice. |
| 23 | Remove filler and nominalizations | In order to continue, perform a check of the file. | To continue, check the file. |
| 24 | Keep the actual degree of uncertainty once | It could potentially fail. | It could fail. |
| 25 | End on the useful fact. Cut generic conclusions. | The pilot ends Friday. Exciting times ahead! | The pilot ends Friday. |

### Precision and readability

| # | What to change | Before | After |
|---|---|---|---|
| 26 | Replace abstract metaphor nouns with their actual meaning | The renewal rate is our north star. | Our main metric is the renewal rate. |
| 27 | Give the mechanism or observation instead of a sales claim | Our intuitive dashboard puts daily sales at your fingertips. | The dashboard shows daily sales. |
| 28 | Split sentences that force a second reading | After import, if a row fails validation, open the report that lists invalid rows. | The import report lists invalid rows. Open it if validation fails. |
| 29 | Name the actor when known and relevant | The token is checked by the server. | The server checks the token. |
| 30 | Remove weak adverbs. Use measurements only when supplied. | Latency fell dramatically from 8 to 5 ms. | Latency fell from 8 to 5 ms. |
| 31 | Prefer familiar words | Utilize the existing form. | Use the existing form. |
| 32 | Cut aphorisms, personification and figurative verbs | The flag whispers its intent through its name. | The flag's name explains its purpose. |
| 33 | Restore articles, verbs and clear relationships | Bad date → exit 2, no file | An invalid date makes the program exit with code 2 without writing a file. |

Cut any sentence that could describe any product and adds no specific
information. Keep related words together. Vary sentence length as needed.

## Check the passage as a whole

**Reject slogan-like pairs, triplets and longer chains.** Check headings,
leads, callouts, captions, UI mockups and closing lines. Changing punctuation
or dropping the third beat leaves the pattern intact. Preserve meaningful
facts elsewhere when shortening a heading.

| Look for | How to edit |
|---|---|
| A balanced pair such as "Small start, clear expansion path" | Use "MVP scope". Describe any actual expansion plan in the text. |
| "Track time. Assign calls. Estimate earnings." as a promotional heading | Use "Time tracking dashboard". Keep the capabilities in the description. |
| Real items or required steps | Keep all items, including a list of CPU, RAM and storage. |
| Repeated openings, dramatic fragments or an imaginary objection | Group related claims. Cut the rhetorical setup and repeated closing line. |
| An unexplained connection, a guess or a disclaimer about the writer | State the supported relationship. Identify what remains unknown and why it matters. |
| A heading echoed by its first sentence, drafting notes or familiar background | Start with what the reader still needs to know. |
| Unnecessary compound hyphens | Keep "a well-documented tool". Write "the tool is well documented". |

## Help readers find what they need

| Reader's task | Useful form |
|---|---|
| Locate a subject | Descriptive headings, one topic per paragraph and links to detail |
| Scan items or compare attributes | Bullets for independent items, one table for comparable facts |
| Follow a sequence | Numbered steps. Use checkboxes only for tracked work. |
| Spot a decision or exact syntax | Selective emphasis, inline code and language-tagged code blocks |
| Understand relationships | A diagram when it helps. The writing method can use `diagram-design`. |
| Find an action | A short, capitalized action such as "Check the department hierarchy". Keep necessary articles. |

Use the destination's supported formatting. Check renderer support and
provide a readable fallback for callouts or disclosures. Keep essential
conditions visible. Explain any exception a table or diagram cannot show
without repeating its contents.

**Before delivery**, reread the rendered wording, including delegated additions.
Read the title and captions on their own. Correct any implied certainty,
slogan or connector dash. Compare facts, dates, conditions, exceptions,
sequence, causality and uncertainty with the source. Keep plans distinct from
completed work. Repair awkward shorthand. No target length justifies dropping
a useful detail.
