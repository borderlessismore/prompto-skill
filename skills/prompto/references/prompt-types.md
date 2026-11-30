# Prompt types: what changes by destination

Identify where the prompt will run before redesigning. The same words can be great as a chat message and poor as a system prompt.

## Contents
1. Chat message (one-off request)
2. System prompt, custom instructions, project instructions
3. Agent and Claude Code tasks (incl. CLAUDE.md)
4. Skill descriptions and SKILL.md
5. Reusable templates with variables
6. Image, video and audio generation tools
7. Other AI models (ChatGPT, Gemini, etc.)

---

## 1. Chat message
- Goal: one great answer now. Brevity is fine if nothing important is missing.
- Most value comes from P, O and T: a clear ask, the context that changes the answer, and the output shape.
- Attach or paste materials rather than describing them.

## 2. System prompt, custom instructions, project instructions
These shape *every* reply, so wording is amplified.
- Describe the situation, audience and purpose first; rules second. A model that understands the situation makes better calls on cases the rules didn't anticipate.
- Explain the reason behind each important rule.
- Resolve conflicts explicitly with priorities (`[priorities]`).
- Calm, plain language. Emphasis on everything means emphasis on nothing, and current models over-apply shouted rules.
- Give default behaviour *and* the escape hatch ("Default to short answers; go long when the user asks for detail").
- For product bots: include how to handle out-of-scope requests and when to hand off to a human.
- Typical structure: who you are and who you serve → context → how to behave (with reasons) → output style → edge cases → examples.

## 3. Agent and Claude Code tasks (incl. CLAUDE.md)
- State the end state and how success is checked ("all tests in `auth/` pass").
- Set the action posture: make changes, or propose them? (`[action-posture]`)
- Name what needs confirmation first: deleting files, force-pushing, sending messages, spending money, anything hard to undo.
- Scope fences: which files or areas to leave alone, no unrequested refactors.
- For long tasks: ask for progress notes or a state file, so work survives context resets.
- CLAUDE.md: short, durable facts and conventions (commands, structure, style rules with reasons). Move rarely needed detail into linked files.

## 4. Skill descriptions and SKILL.md
- `description` is how a skill gets picked from many, so it carries the triggering. Write it in third person ("Processes…", not "I can…"), and include both **what it does** and **when to use it**, with the words users actually type. Max 1,024 characters.
- Skills tend to under-trigger, so a slightly "pushy" description that lists trigger situations helps.
- `name`: lowercase, digits and hyphens, at most 64 characters, and it can't contain "claude" or "anthropic".
- Body: concise (under ~500 lines), imperative, explains *why*, points to reference files one level deep for detail.

## 5. Reusable templates with variables
- Mark variables clearly: `{{audience}}`, `{{tone}}`, `{{source_text}}`.
- Put variable content inside tags so substituted text can't blur into instructions.
- Add a one-line usage note above the template.

## 6. Image, video and audio generation tools
Claude doesn't generate images itself, but Prompto can still improve prompts meant for those tools.
- Image prompts reward concrete visual nouns: subject, setting, composition and framing, lighting, colour palette, medium and style, mood, aspect ratio.
- Many image tools respond to comma-separated descriptors better than full sentences; some (newer ones) prefer natural sentences. Ask which tool if it matters.
- Don't add named living artists' styles or real people's likenesses; describe the qualities you want instead (e.g. "bold flat shapes, limited warm palette").
- PROMPTO still applies loosely: Purpose (what the image is for), Target output (format, ratio), Parameters (what must or mustn't appear).

## 7. Other AI models
- The core of PROMPTO (clear purpose, context, materials, constraints, output spec) transfers to every major model.
- XML tags are a Claude-friendly habit; other models handle them fine, but Markdown headings are an equally good separator if the user prefers.
- Claude-specific notes (calibrated emphasis, adaptive thinking) are generally good practice elsewhere too; mention model-specific advice only when you're confident.
