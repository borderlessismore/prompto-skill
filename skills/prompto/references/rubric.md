# The PROMPTO Method: scoring rubric

## Contents
1. The seven dimensions
2. Scoring anchors (0 / 1 / 2 / N/A)
3. Calculating the Prompto Score
4. Red flags to look for
5. Calibration examples

---

## 1. The seven dimensions

| Letter | Dimension | The question it asks |
|---|---|---|
| **P** | Purpose | Is the goal clear, and would we know a good result when we see it? |
| **R** | Role & audience | Is it clear who Claude should be (if it matters) and who the output is for? |
| **O** | Outline of context | Does Claude get the background and the *why* it needs? |
| **M** | Materials & examples | Are inputs supplied and clearly separated? Are examples given where style or format matters? |
| **P** | Parameters | Are scope, constraints and priorities stated, positively, with reasons? |
| **T** | Target output | Are format, length, structure and tone specified? |
| **O** | Optimised for the model | Does it suit how current models read prompts and where it will run? |

The acronym is a teaching aid: users remember it, so mention the letters in change logs when helpful ("that's the **T** in PROMPTO").

## 2. Scoring anchors

Score each dimension 0, 1 or 2, or N/A.

**P · Purpose**
- 0: The goal is missing or could mean several different tasks ("help with my essay").
- 1: The task is clear but the success criteria aren't ("write a product description").
- 2: Task and what "good" means are both clear ("…that makes a busy parent understand in 10 seconds why this lunchbox stays cold for 8 hours").

**R · Role & audience**
- 0: Output depends heavily on audience or expertise, and neither is given.
- 1: One of the two is implied but not stated.
- 2: Audience is explicit; a role is given when expertise or perspective matters.
- N/A: Simple factual or mechanical tasks where neither changes the answer (unit conversion, "fix the typo").

**O · Outline of context**
- 0: Claude would need to guess key facts (project, situation, constraints behind the ask).
- 1: Some context, but missing the *why*, or missing a fact that changes the answer.
- 2: Enough background for a capable newcomer to do excellent work, including the motivation.

**M · Materials & examples**
- 0: The prompt refers to material that isn't there ("rewrite my bio" with no bio), or data is tangled into instructions so the two can't be told apart.
- 1: Materials are present but not clearly separated, or examples are missing where tone or format is the whole point.
- 2: Inputs are supplied and delimited (tags, headings or code blocks); relevant, varied examples where they help.
- N/A: The task needs no input material and is not style-sensitive.

**P · Parameters**
- 0: No constraints where they clearly matter, or constraints contradict each other.
- 1: Constraints exist but are mostly negative ("don't…"), unexplained, or not prioritised.
- 2: Scope, must-haves and trade-offs are stated plainly, framed positively, with reasons where non-obvious.

**T · Target output**
- 0: Nothing about format or length where it obviously matters.
- 1: Partially specified ("short", "a list") but open to wide interpretation.
- 2: Format, length, structure and tone are concrete enough that two people would picture the same output.

**O · Optimised for the model**
- 0: Patterns that actively hurt current models: ALL-CAPS shouting, "CRITICAL/MUST" on everything, stacked unrelated asks, a vague verb for a concrete action, wording suited to a different destination.
- 1: Works, but would benefit from calibration: some needless emphasis, missing structure for a long prompt, unclear action posture for an agent.
- 2: Plain, calm instructions; structure that matches the length; suited to its destination (see `prompt-types.md`).

## 3. Calculating the Prompto Score

```
score = round( sum_of_points / (2 × number_of_scored_dimensions) × 100 )
```

N/A dimensions are left out of both the sum and the count.

| Score | Band | Meaning |
|---|---|---|
| 90–100 | ✨ **Presto!** | Ready to use. Minor polish at most. |
| 70–89 | 🎵 **Almost there** | Works; one or two changes will lift the output noticeably. |
| 40–69 | 🎚️ **Needs tuning** | Claude will have to guess about important things. |
| 0–39 | 📝 **Rough draft** | The core ask or context is missing. Start with Purpose. |

For a redesign, also give the estimated score of the new version. Be honest: if a placeholder still needs the user's input, the new score assumes it gets filled, and you should say so.

## 4. Red flags

Scan for these; each usually maps to a dimension and a technique tag.

- **Vague quality words**: "good", "engaging", "better", "professional" with no definition → P, T · `[success-criteria]`
- **Stacked asks**: several unrelated tasks in one prompt → O · `[decompose]`
- **Contradictions**: "be brief" and "cover everything in detail" → P(arameters) · `[priorities]`
- **Shouting**: ALL CAPS, "CRITICAL", "NEVER EVER", repeated "MUST" → O · `[calibrated-emphasis]`
- **Negative-only rules**: a list of don'ts with no do's → P(arameters) · `[positive-framing]`
- **Missing material**: references to text, files or data that aren't present → M · `[supply-materials]`
- **Data mixed with instructions**: long pasted content with instructions scattered through it → M · `[xml-structure]`, `[long-context-order]`
- **Ambiguous verb**: "look at", "help with", "can you suggest" when an edit is wanted → O · `[explicit-action]`
- **Hidden audience**: output quality depends on the reader, who is never named → R · `[audience]`
- **Prompt-style mismatch**: a heavily formatted prompt asking for natural prose, or vice versa → T · `[style-mirroring]`
- **Over-scaffolding**: a simple question buried under role, rules and XML → O · `[right-size]`
- **No room for uncertainty**: factual tasks that implicitly forbid "I don't know" → P(arameters) · `[allow-uncertainty]`

## 5. Calibration examples

**"write a blog post about remote work, make it good"**
P1 · R0 · O0 · M N/A · P0 · T0 · O1 → 2/12 → **17 · Rough draft**.
The topic is clear (P1) but "good" is undefined; no audience, angle, length or tone.

**"What's the capital of Australia?"**
P2 · R N/A · O N/A · M N/A · P N/A · T N/A · O2 → 4/4 → **100 · Presto!**
Simple factual questions are complete as they are. Say so and don't invent improvements; this shows Prompto has judgment.

**A 40-line support-bot system prompt with a clear role, rules in ALL CAPS, "always be brief" and "always explain fully", no examples**
P2 · R2 · O1 · M1 · P0 · T1 · O0 → 7/14 → **50 · Needs tuning**.
The two biggest wins: resolve the contradiction with an explicit priority, and replace the shouting with plain rules plus reasons.
