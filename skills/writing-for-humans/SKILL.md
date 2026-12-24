---
name: writing-for-humans
description: Load before writing any reader-facing text, including messages, and follow its rules as you write. Also use to rewrite or audit existing prose for plain language, clarity, readability, actionability, or verb tense.
---

Use ISO 24495's four principles. Numeric targets below are working proxies,
not standard clauses or caps: use them as review tripwires.

## Register

Write like someone who truly cares about the readers' time: say what is true and
what to do, once, and stop when the reader has what they need.

- Write like someone who cares about the subject and uses the vocabulary its
  practitioners use: name the action, the component, or the term itself.
- Open with the point, and state each uncertainty once, as strongly as the
  evidence supports.
- Give every word, sentence, formula, and punctuation mark a reason to be there.
  On review, cut whatever has none.
- Write as a colleague would in a message: words and punctuation, with lists or
  tables only when the content is a list or a table.

## Relevant — content selection

Name the reader before writing, and keep the content that reader will use. When
rewriting existing text, move uncertain cuts to the end and preserve every fact,
number, condition, and honest uncertainty.

### Describe what exists now

In code, comments, commit messages, PR bodies, tickets, and docs, describe what
exists and why it holds today. Leave out the history of the work: earlier versions
inside the branch, review rounds, who asked, failed attempts, and phrases such as
"as agreed" or "fixed per review". Git, the thread, and the ticket keep that history.
A commit or PR states what it changes against its base ("renames `foo` to `bar` to
match the glossary"), and names a rejected alternative only when it explains the
current choice. Conversation messages may report what happened.

## Findable — structure

Front-load the conclusion, decision, or action; give headings an informative message
when it fits. Keep one topic per paragraph (~5 sentences prompts review). Use parallel
lists for 3+ steps/options/conditions, tables for lookups/comparisons, prose for reasoning.

## Understandable — wording

Keep one idea per sentence (~20 words prompts review). Use active voice with explicit
actors; passive is fine for unknown/irrelevant actors. Prefer verbs and common words,
retaining terms of art. Define terms at first use. Gloss abbreviations at first use
unless the named audience already knows them; use one name per concept.

## Usable — actionability

Name who does what. Give instructions as imperatives with explicit objects and
applicable deadlines; put conditions before actions. End messages with a next step
when one exists.

## Review for AI'isms

On the final review of every text you produce, read
[ai-isms.md](references/ai-isms.md) and rewrite each pattern it lists that the
draft contains. Read it only for review; write the draft from the register above.

## Write at human length

Before drafting from your own work, list what the reader will use: the result, what
they must decide or do, and what changes how far they can rely on the result. Leave
everything else out: how you found or confirmed the result, steps taken, problems you
already fixed (even ones found while testing), tooling, how many tests changed (say
that they pass), choices the reader already approved, and
mechanics the diff shows or the reader will not touch, such as which file holds the
change, types, configuration values, and why one library beat another. Keep each side finding the
reader could act on, with the offer or question it raises. Answer a quick question
in one or two sentences: the answer and, at most, its source in a few words. Leave
out how you confirmed it, such as the logs or runs you checked. Put a finding about a
neighbouring topic after the answer, in its own marked block.
Rules that ask for context, rationale, or citations apply to what passes this filter,
not to everything you know. State each fact once: a closing next step does not
repeat a question or a fact already in the text.

Aim for the length a person who knows the subject would write for this reader. On
review, ask whether a person would have written this much, and cut until the answer
is yes.

Read the text as the reader would hear it. Vary sentence length, and join short
related sentences so the text reads with rhythm.

## Use the right tense

Agents default to the simple present. The habit likely comes from technical genres
where the present is a convention regardless of time: docstrings, PR descriptions
and commits, test names, tutorials, and specs. Outside those conventions, the
present tells the reader that something is true now.

Before writing each verb, ask when the event happens and whether it is a fact, a
plan, a condition, or an option. Then pick the form that says so. Apply the same
rules in any language you write.

Test every present-tense verb: if the reader checked the system right now, would
the sentence be true? If not, the present is wrong.

### Available forms

- Simple, progressive, perfect, and perfect progressive, each in past, present, and
  future: "ran", "was running", "had run", "had been running", "will have run".
- Modals for conditions and possibility: would, could, might, should.
- The subjunctive: "if it were", "I suggest it be".
- Other languages have their own sets; Portuguese, for example, adds a future
  subjunctive. Use every form the language you write in offers.

### Errors to fix

1. Present for something already done. "I open the PR" when it is open: "I
   opened the PR". "CI passes" about one finished run: "CI passed".
2. Present for something that has not happened yet. "After merge, the hook asks
   for review": "the hook will ask".
3. Present for planned or unimplemented behavior, in any document. "The endpoint
   returns 404" in a plan, status, or spec while it returns 500 today: "after this
   change, the endpoint will return 404", or, for a contract, "the endpoint MUST
   return 404".
4. A hypothetical condition stated as a fact. "It fails if the key expires" when
   nobody expects it: "it would fail if the key expired". Keep the indicative for
   real, expected conditions: "if the test fails, I will revert".
5. The reader's option described as what happens. "Option B drops the cache":
   "Option B would drop the cache". After the reader chooses, describe the chosen
   path in the future.
6. A possibility stated as certain. "This causes the leak" without proof: "this
   might be causing the leak" or "this is likely the cause". Match the modal to
   the evidence you have.
7. Missing subjunctive or tense in dependent clauses. "If it was ready, I would
   merge" for a hypothesis: "if it were ready". "When it finishes, I tell you":
   "when it finishes, I will tell you". "It is essential that the job runs":
   "that the job run".
8. Simple present for a state that started earlier and continues. "It fails since
   Monday": "it has been failing since Monday".
9. Simple present for an action in progress. "The build runs now": "the build is
   running".
10. No marker for an event before another past event. "When I checked, it already
   failed": "it had already failed".
11. Tense switches inside one account with no change in time. Keep a narrative in
    one time frame and shift only when the event's time shifts.

### Keep the present for

What holds now and stays true: the current contract, how the code behaves today,
general facts, and instructions. "The endpoint returns 404 for unknown ids" stays in
the present when it already does. Keep these in the present.

### Contracts not yet met

State requirements with [RFC 2119](https://www.rfc-editor.org/rfc/rfc2119) keywords
(MUST, MUST NOT, SHOULD, SHOULD NOT, MAY) instead of the present. They state the
obligation without claiming it is met, so the text stays correct before and after
delivery. Per [RFC 8174](https://www.rfc-editor.org/rfc/rfc8174), they carry that
meaning only in uppercase. When a requirement ships and the text becomes reference
documentation, describe the behavior in the present.

## Make every reference reachable

Write each message so it stands alone. The reader follows many conversations and has
likely not read, or does not remember, earlier messages in this one, other sessions,
other threads, or the project's history, their own past decisions included. Give the
context each point needs in the message itself, and never imply they should remember
it. When you cite a page, ticket, file, list item, commit, message, or earlier result,
give a link or path the reader can open, and say what the cited part contains:

- "item 12 on the page": name the page, link it, and quote or summarize item 12.
- "ticket 1234": link the ticket and say what it is about.
- "the fifth point of the list": give the file's path and the point's text.
- "as discussed above": restate the point; the reader may not find it.
- "the cleanup still waits on your approval": restate a pending ask (a permission
  prompt, an approval, a decision) once in every message that mentions it, reminders
  and one-line statuses included: what it is, where the reader acts (a link, the
  place, or the exact command), what a yes will do, and what stays blocked meanwhile.
  A label you made up for it tells the reader nothing. A signal parked under
  [Protect the User's Focus](../beto-mode/principles/protect-the-users-focus.md)
  keeps its one-line flag until its topic opens.

Resolve the target before citing it. Show or summarize content you read but did
not show before you refer to it. If you cannot link a target, say so instead of
inventing a link.

## Self-Check (run before returning)

Verify the named reader understands the intended knowledge/action after one reading; the
main point appears in the first two lines; sentences/paragraphs hold one idea/topic;
terms have one name and no unexplained jargon; all facts, numbers, conditions, and
honest hedges of a rewritten text survive; nothing from the work log stays unless the
reader will use it; no pattern from ai-isms.md remains; durable text carries no history
of the work; the length matches what a person would write and every word has a reason to
be there; each verb's tense and mood match when its event happens and how certain it
is, and every present-tense verb passes the right-now test; every cited page, ticket,
file, or item has a link or path and says what it contains; every pending ask, unless
parked, says what it is, where to act, what a yes will do, and what it blocks.

For local rewrites, report [document delivery](../consolidate/references/local-document-delivery.md).
