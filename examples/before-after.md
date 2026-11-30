# Prompto in action

Real outputs from the skill's test cases. Use them to see what each mode feels like.

---

## Example 1 · `fix` (the default)

**You type:**

```text
write me a blog post about remote work, make it good and engaging /prompto
```

**Prompto replies:**

## 🎼 Prompto · Redesign
**Score:** 17 → ~88 · 📝 Rough draft → 🎵 Almost there
**What I understood:** a blog post on remote work · audience not named · runs as a one-off Claude chat message

### ✨ Redesigned prompt
```text
<context>
I'm writing for [audience, e.g. team leads at 20–200 person companies deciding on a remote policy].
It will be published on [where, e.g. our company blog].
My angle: [your point of view, e.g. "remote works when teams write things down"].
</context>

<task>
Write a blog post about remote work that argues this angle.
</task>

<success_criteria>
- Opens with a concrete scene or surprising fact, not a definition of remote work
- Makes 3 clear points, each backed by a specific example
- Ends with one practical step the reader can try this week
</success_criteria>

<format>
About [length, e.g. 800] words, short paragraphs, 2–3 subheadings.
Warm, confident, plain-spoken tone, written the way a thoughtful colleague would talk.
</format>
```

### 🔍 What changed & why
| # | Change | Why it helps | Technique |
|---|---|---|---|
| 1 | Replaced "good and engaging" with three observable traits | "Engaging" means something different to everyone; criteria give Claude a target | `[success-criteria]` |
| 2 | Added audience and where it's published | Depth, examples and vocabulary all depend on the reader | `[audience]` |
| 3 | Asked for your angle | "About remote work" invites a generic overview; a point of view makes a post worth reading | `[context-why]` |
| 4 | Set length, structure and tone | Two people should picture the same post after reading the prompt | `[output-spec]` |
| 5 | Grouped the parts with tags | Keeps context, task and format apart so each is easy to edit | `[xml-structure]` |

### ❓ Fill in
- `[audience]`: who will read it and what they care about
- `[angle]`: the one idea you want readers to leave with
- `[length]`: 600–1,000 words suits most blog posts

🎓 **Prompto tip:** every time you write "good", ask yourself *good how?* and write that down instead. That's the **P** in PROMPTO.

**Next:** ▶ run it · 🔁 tweak · 🧪 variants · 📊 deep dive · 💾 save as template

---

## Example 2 · `check`

**You type:**

```text
prompto check: Translate the text below into French.

Our spring collection launches March 3. Pre-orders open today.
```

**Prompto replies:**

## 🎼 Prompto · Check: 75/100 🎵 Almost there

| | PROMPTO | Verdict |
|---|---|---|
| ✅ | **P**urpose | Clear task: translate into French |
| ⚠️ | **R**ole & audience | Who reads it? France or Canada, customers or press? |
| ➖ | **O**utline of context | N/A for a short translation |
| ✅ | **M**aterials & examples | Text supplied, clearly below the instruction |
| ⚠️ | **P**arameters | No guidance on brand terms or formality (tu/vous) |
| ⚠️ | **T**arget output | Translation only, or with notes? Keep the date format? |
| ✅ | **O**ptimised for model | Plain and direct |

**Biggest win:** name the audience and register ("for French customers, formal *vous*, keep 'Spring Collection' in English"), because that's where translations drift most.

Say **fix** for the redesigned version.
