# Categories

Seven ways a line can fail its reader. Each has a principle, a few tactics, and two examples from different kinds of writing. The tactics are judgement, not formulas: a rewrite that follows them mechanically starts to sound templated, which is the problem this skill exists to fix. When a fix starts to feel like a pattern, vary it.

The models: Paul Graham for technical pieces (plain words, short sentences, explained to a smart friend); Noah Smith for non-technical argument (the point first, steps labelled, numbers in context); Steven Pinker on the curse of knowledge and classic style; George Orwell and William Zinsser on cutting clutter.

## 1. Clarity for a cold reader

The writer knows the background; the reader does not. Write for the person who was not in the room.

- Explain it the way you would to a smart friend outside the field (Graham).
- Write in classic style: show the reader something, as if pointing at it, and treat them as capable but not in the room (Pinker).
- Name what an abstraction stands for. "Process", "framework" and "capability" usually mean something specific that people or systems do; say that (Pinker).
- Put the concrete thing first, then the general point. An abstraction lands only when the reader has an example to hang it on (Graham).
- Swap insider shorthand for the everyday word, rather than adding a definition beside it.
- Explain a term only if the reader needs the term itself; otherwise use the plain word and skip the term.

Examples:

- Slide: "live a median of 2.4 days after commit" → "half are live within 2.4 days"
- Status email: "Blocked on the IAM role for the ETL job" → "The nightly data import is waiting on an access permission from IT"

## 2. Say what happens

A line should name what actually happens, not how it feels.

- Ask "what physically happens?" and write that.
- Prefer the accurate verb to an impressive one. Plain words over impressive ones (Graham).
- When a line cannot be stated as something checkable, cut it rather than reword it.
- If a line will not come out plainly, the thinking behind it is not finished yet. Settle what you mean, then write it (Zinsser).

Examples:

- Slide: "Problem releases stop themselves" → "Failed checks stop a release"
- Proposal: "This initiative will unlock significant operational efficiencies" → "This removes the weekly manual export, about 3 hours of work every Friday"

## 3. Point first

The reader should know the point before the support for it.

- State the claim in the first lines; support comes after (Smith).
- A headline carries the main idea, not one detail of it. If it only describes one item underneath, it is in the wrong place.
- Lay a longer argument out in steps the reader can follow and name (Smith).
- Open with the useful or surprising part, not the background (Graham).

Examples:

- Slide: "Back the service with an agreed service level" (the slide was about tracking availability monthly) → "Track availability every month"
- Decision memo: "Following last week's discussions and a review of the options, we recommend option B" → "We recommend option B. It costs less and ships two weeks sooner; the comparison follows."

## 4. Concise

Fewer, better-chosen words beat more precise ones. A clear rewrite is usually shorter than the original, rarely longer.

- Cut anything that does not earn its place (Graham). Read each word and ask what the line loses without it.
- Prefer the short word to the long one, and the active voice to the passive, unless the result reads worse (Orwell).
- Clutter dilutes the words that work: filler, doubled phrases, and qualifiers that change nothing (Zinsser).
- Choose the word that is accurate enough for this reader, instead of stacking qualifiers to make the claim exact. Exactness that matters goes in notes or an appendix.
- One idea per sentence; split, then trim each half.
- Explanation belongs where there is room for it. On a slide, the speaker can say it.

Examples:

- Slide: "Required checks and an automated code review before merge" → "Checks and review must pass first"
- Ticket: "In order to ensure that users are able to log in successfully, we need to make sure the reset link works" → "Fix the password reset link so users can log in"

## 5. Pace

Writing should move, so the reader wants the next sentence.

- Vary length. A longer sentence opens an idea up; a short one lands it.
- Join related sentences with words that carry the logic (so, since, which means), instead of stacking separate statements.
- Read it aloud. Where you would stumble or run out of breath, rewrite.

Examples:

- Agenda line: "Where CI/CD fits, how releases worked before, the route now" → "How a change went live before, and how it does now"
- Wiki page: "The job runs nightly. It reads the files. It loads them. It sends a report." → "Each night the job loads the day's files into the database, then sends a report."

## 6. Read as written by a person

Some shapes read as generated even when the content is good, and readers stop trusting what follows.

- Lists of three abstract qualities ("well-governed, reliable, automated"). Three concrete things read fine; three adjectives read as filler. Keep the one that matters.
- Slogan labels that would fit any document ("From Manual to Automated"). Say what this section is about.
- Set pieces: a "not X, but Y" turn, a colon reveal, a closing line that restates the point. Keep a contrast only when the contrast is the point.
- Stock phrases the reader has seen many times; their eyes slide over them. Use a plain fresh phrase or none (Orwell).
- Fragments where a sentence would do. Notes on a slide are fine as labels; a sub-headline should be a sentence.

Examples:

- Section title: "From Manual to Automated" → "How a Change Goes Live"
- Email opener: "In today's fast-paced landscape, robust, scalable and secure solutions are essential." → "The current setup fails when traffic doubles, which happened twice last month."

## 7. Honest weight

Give each claim the weight the evidence supports, no more and no less.

- Put every number in context: compared with what, over which period (Smith).
- Carry the qualifier that changes the meaning ("since 22 Oct"), and drop the ones that do not.
- Do not round in your own favour, and say "done" only when it is.
- Name the strongest objection or limit, and answer it plainly (Smith). An honest limit makes the claims around it believable.
- Keep the tone direct and free of hype (Smith).

Examples:

- Slide: "A named person approves every release" → "A named person approves every release, since 22 Oct"
- Status update: "The migration is complete" → "9 of 11 services have moved; the last two move next week"
