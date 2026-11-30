# Technique library

Each technique has a **tag** used in change logs, so users start recognising the moves. Each entry: what it is, why it works, a mini before → after, and when *not* to use it (knowing when to skip a technique is half of good prompt design).

## Contents
- Clarity & intent: `[success-criteria]` `[explicit-action]` `[audience]` `[role]` `[context-why]`
- Structure: `[xml-structure]` `[long-context-order]` `[decompose]` `[supply-materials]` `[placeholders]`
- Constraints: `[positive-framing]` `[priorities]` `[scope-limits]` `[allow-uncertainty]`
- Output: `[output-spec]` `[examples]` `[style-mirroring]`
- Model fit: `[calibrated-emphasis]` `[right-size]` `[reasoning-space]` `[self-check]` `[quote-grounding]` `[action-posture]`

---

## Clarity & intent

### `[success-criteria]` Define what "good" means
Replace vague quality words with observable traits.
*Why:* "good" means something different to every reader; criteria give Claude a target.
`make it engaging` → `open with a surprising fact, keep sentences under 20 words, end with one question for the reader`
*Skip when:* the task is mechanical and quality is binary (convert, extract, fix).

### `[explicit-action]` Use the verb you mean
*Why:* current models take the request literally. "Can you suggest…" gets suggestions; "Rewrite…" gets a rewrite.
`can you look at my intro?` → `Rewrite my intro so the main claim comes in the first sentence.`
*Skip when:* the user really does want options or feedback rather than an edit.

### `[audience]` Name the reader
*Why:* vocabulary, depth and examples all depend on who reads the output.
`explain inflation` → `explain inflation to a 14-year-old who gets pocket money`

### `[role]` Give a role when expertise or perspective matters
*Why:* even one sentence of role focuses tone and domain knowledge.
`review this contract` → `You're a pragmatic contracts lawyer reviewing this for a small design studio.`
*Skip when:* the role adds nothing ("You are a helpful assistant") or the task is simple.

### `[context-why]` Explain the motivation
*Why:* knowing *why* lets Claude make good calls in situations the rules didn't cover.
`never use ellipses` → `this will be read aloud by a text-to-speech engine, so avoid ellipses; it can't pronounce them`

---

## Structure

### `[xml-structure]` Separate instructions, context and input
*Why:* tags stop Claude confusing pasted material with instructions, and make long prompts easy to edit.
```
<context>…</context>
<instructions>…</instructions>
<draft>…pasted text…</draft>
```
*Skip when:* the prompt is a few lines; headings or a single code block are enough.

### `[long-context-order]` Long material first, question last
*Why:* with long documents (thousands of words), putting the material above the instructions and the question at the end gives noticeably better answers.
*Skip when:* there's no long input.

### `[decompose]` One job per prompt, or clear numbered steps
*Why:* stacked unrelated asks dilute attention; separate steps (or separate prompts, a "chain") make each part better and easier to check.
`summarise this, translate it to Spanish and write 5 tweets` → three steps, or three prompts where each uses the previous result.

### `[supply-materials]` Include what you refer to
*Why:* Claude can't edit a bio it hasn't seen; it will invent one.
`improve my LinkedIn summary` → `Improve my LinkedIn summary below. <summary>…</summary>`

### `[placeholders]` Mark unknowns instead of inventing them
*Why:* keeps the redesigned prompt truthful and shows the user exactly what to fill in.
`Audience: [who reads this? e.g. first-time founders]`

---

## Constraints

### `[positive-framing]` Say what to do
*Why:* models steer better toward a target than away from a list of things to avoid.
`don't use markdown` → `write in smoothly flowing paragraphs`
*Skip when:* a single hard limit is clearest as a "don't" (and give its reason).

### `[priorities]` Resolve trade-offs explicitly
*Why:* when rules conflict, Claude has to guess which wins.
`be brief. explain everything fully.` → `Default to 2–3 sentences. Go longer only when the user asks "why" or the steps are safety-related.`

### `[scope-limits]` Fence the task
*Why:* stops scope creep (extra features, rewritten sections nobody asked about).
`Change only the second paragraph; leave the rest word for word.`

### `[allow-uncertainty]` Permit "I don't know"
*Why:* reduces confident guessing on factual or research tasks.
`If the document doesn't say, answer "not stated" rather than inferring.`

---

## Output

### `[output-spec]` Format, length, structure, tone
*Why:* two people should picture the same output after reading the prompt.
`a short summary` → `a 3-bullet summary, each bullet under 15 words, neutral tone`

### `[examples]` Show 1–3 varied examples
*Why:* examples convey style and format more reliably than description. Vary them so Claude doesn't copy one too closely, and wrap them in `<example>` tags.
*Skip when:* the format is standard and easy to describe, or examples would anchor creativity you want to stay open.

### `[style-mirroring]` Write the prompt the way you want the answer
*Why:* a prompt full of bullets and headings tends to get bullets and headings back; flowing prose invites prose.

---

## Model fit

### `[calibrated-emphasis]` Swap shouting for reasons
*Why:* current Claude models follow instructions closely and over-apply anything in CAPS or marked CRITICAL. Plain instructions with a reason work better than volume. Many people learned to shout at older models; this is one of the most valuable habits to unlearn.
`YOU MUST ALWAYS CITE SOURCES!!!` → `Cite a source for each factual claim, so readers can check it.`

### `[right-size]` Match the prompt's weight to the task
*Why:* over-scaffolding a simple ask adds noise and can make answers stiff. Under-specifying a complex ask forces guessing.
*Signal:* if the redesign is 5× longer than the task needs, cut.

### `[reasoning-space]` Invite reasoning on hard problems
*Why:* multi-step analysis, maths or decisions improve when Claude works through the problem before answering. With extended thinking on, a general "consider this thoroughly" often beats a hand-written step list. Without it, ask for reasoning first and the final answer in `<answer>` tags.
*Skip when:* the task is simple; it only adds length.

### `[self-check]` Ask for a quick verification
*Why:* "Before finishing, check the result against the criteria above" catches errors on quality-critical tasks.
*Skip when:* the latest models already verify well unprompted on that task; don't stack it everywhere.

### `[quote-grounding]` Quote first, then answer
*Why:* for long documents, extracting relevant quotes before answering keeps answers anchored to the source.

### `[action-posture]` Tell agents whether to act or advise
*Why:* agentic tools need to know if they should make changes or only propose them, and when to stop and ask (deleting files, sending messages, anything hard to undo).
`look into the failing tests` → `Find why the auth tests fail and fix the cause. Ask before changing any test file.`
