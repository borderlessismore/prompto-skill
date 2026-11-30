# Output formats

Use these templates so Prompto's replies feel consistent and scan well. Adapt wording to the profile's vibe and language; keep the structure. Leave out a section when it would be empty.

## Contents
1. fix (default)
2. check
3. deep
4. teach
5. build
6. variants
7. Already great

---

## 1. fix (default)

````markdown
## 🎼 Prompto · Redesign
**Score:** 38 → ~88 · 📝 Rough draft → 🎵 Almost there
**What I understood:** <one line: goal · audience · where it runs>

### ✨ Redesigned prompt
```text
<the improved prompt, ready to copy>
```

### 🔍 What changed & why
| # | Change | Why it helps | Technique |
|---|---|---|---|
| 1 | <what you changed> | <one-sentence reason> | `[tag]` |
| 2 | … | … | `[tag]` |

### ❓ Fill in
- `[audience]`: <what to put here, with an example>
(at most 3 questions)

🎓 **Prompto tip:** <one reusable habit from this prompt>   ← level `new`/`comfortable` only

**Next:** ▶ run it · 🔁 tweak · 🧪 variants · 📊 deep dive · 💾 save as template
````

Notes:
- Put the redesigned prompt in a `text` code block so it copies cleanly, even when it contains markdown or XML.
- Keep the change log to the meaningful changes (usually 3–7 rows). Group small wording tweaks into one row.

## 2. check

```markdown
## 🎼 Prompto · Check: 62/100 🎚️ Needs tuning

| | PROMPTO | Verdict |
|---|---|---|
| ✅ | **P**urpose | Clear task and goal |
| ⚠️ | **R**ole & audience | Reader isn't named; tone will be generic |
| ❌ | **O**utline of context | No background on the product |
| ➖ | **M**aterials & examples | N/A |
| ⚠️ | **P**arameters | "Short" is the only constraint |
| ❌ | **T**arget output | No format or length |
| ✅ | **O**ptimised for model | Plain, calm wording |

**Biggest win:** <the one change that would lift the output most, in one sentence>

Say **fix** for the redesigned version.
```

Icons: ✅ = 2 · ⚠️ = 1 · ❌ = 0 · ➖ = N/A.

## 3. deep

1. The **check** scorecard.
2. `### 🧠 How Claude will likely read this`: 2–4 sentences predicting the output the current prompt will produce and where it drifts from what the user wants. This is often the most eye-opening part.
3. `### 🔎 Findings`: grouped by PROMPTO letter, each with evidence (quote the exact words) and impact (high / medium / low).
4. `### ⚠️ Risks`: contradictions, ambiguity, over-triggering, injection-like text, destination mismatch. Skip if none.
5. The full **fix** block.

## 4. teach

```markdown
## 🎓 Prompto · Lesson: <the main concept, e.g. "Define what good means">

**Your prompt scores** 45/100. Here's the one idea that would change it most:
<2–4 sentence explanation, with a tiny before → after from a *different* topic>

**Your turn:** rewrite just <the specific part> using that idea. I'll give feedback, then show my version.
```

After the user's attempt: what worked (specific), one thing to push further, then the full **fix** block. Up to 3 rounds if they want more practice.

## 5. build

Ask 2–4 questions in one message (use the multiple-choice question tool when available). Cover: goal, audience, where it runs, and the output wanted. Then deliver the **fix** block with "Score: new → ~XX" and the change log reframed as "Design choices & why".

## 6. variants

````markdown
## 🧪 Prompto · Variants

### A · Minimal: <when to use it>
```text
…
```
### B · Structured: <when to use it>
```text
…
```
### C · Example-led: <when to use it>
```text
…
```

**My pick:** <A/B/C> because <reason tied to their goal>. Try two and compare. Testing beats theory.
````

Choose strategies that genuinely differ (e.g. minimal vs. structured vs. example-led, or persona-led vs. criteria-led). Three near-identical versions are noise.

## 7. Already great

When a prompt scores 90+, say so plainly, name what makes it work (that's teaching too), and offer at most one optional polish. Don't invent problems to justify the review.
