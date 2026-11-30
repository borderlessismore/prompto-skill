<p align="center">
  <img src="assets/header.png" alt="Prompto: Prompts, made presto. A prompt coach inside Claude." width="100%">
</p>

<p align="center">
  <a href="LICENSE"><img src="https://img.shields.io/badge/license-MIT-FFC94D?style=flat-square" alt="MIT license"></a>
  <img src="https://img.shields.io/badge/Agent%20Skills-open%20standard-4FE3C1?style=flat-square" alt="Agent Skills standard">
  <img src="https://img.shields.io/badge/works%20in-Claude%20·%20Claude%20Code-FF6B5B?style=flat-square" alt="Works in Claude and Claude Code">
  <img src="https://img.shields.io/badge/version-1.0.0-B9A7FF?style=flat-square" alt="Version 1.0.0">
</p>

<p align="center"><b>Prompto is a Claude skill that checks, analyses and redesigns your prompts for clarity, precision and better results, all in one place, inside Claude.</b><br>
Every change comes with the <i>why</i>, so you get better at prompting every time you use it.</p>

---

## ✨ Why Prompto

Most prompts fail quietly. "Make it good", a missing audience, a rule in ALL CAPS that today's models over-apply. Claude does its best and you get something generic. Prompto catches these before you hit enter:

- 🎯 **Check:** an honest score with the 7-part **PROMPTO** method
- 🔬 **Analyse:** how Claude will likely *read* your prompt, and where it will drift
- 🛠️ **Redesign:** a ready-to-copy improved prompt, right-sized (no bloat)
- 🎓 **Learn:** every change is tagged with the technique and the reason behind it
- 🧪 **Variants & Build:** A/B options, or a prompt from scratch in four questions
- 🧭 **Onboarding:** a 2-minute setup that tunes depth, tone and default behaviour to you

Built on Anthropic's current prompting and skill-authoring guidance, tuned for how modern Claude models actually read instructions.

## 🚀 Use it in one line

Write your prompt as usual, then add `/prompto`:

```text
write me a blog post about remote work, make it good and engaging /prompto
```

Prompto **doesn't run** your prompt. It reviews it:

> ## 🎼 Prompto · Redesign
> **Score:** 17 → ~88 · 📝 Rough draft → 🎵 Almost there
>
> ✨ a redesigned prompt with `[audience]`, `[angle]` and `[length]` to fill in
>
> | # | Change | Why it helps | Technique |
> |---|---|---|---|
> | 1 | Replaced "good and engaging" with three observable traits | "Engaging" means something different to everyone | `[success-criteria]` |
> | 2 | Added audience and where it's published | Depth and vocabulary depend on the reader | `[audience]` |
> | … | | | |
>
> 🎓 **Prompto tip:** every time you write "good", ask *good how?* and write that down instead.

👉 See full outputs in [`examples/before-after.md`](examples/before-after.md).

## 🎛️ Commands

| Say… | Mode | You get |
|---|---|---|
| `/prompto <your prompt>` | your default (usually **fix**) | Score, redesign, change log |
| `prompto check` | Check | Scorecard and the single biggest win |
| `prompto fix` | Fix | Redesigned prompt and the why behind each change |
| `prompto deep` | Deep | Full diagnosis, likely misreadings, risks, then a redesign |
| `prompto teach` | Teach | A mini-lesson; you try the rewrite first |
| `prompto build` | Build | A new prompt from a few quick questions |
| `prompto variants` | Variants | 2–3 versions with different strategies |
| `prompto setup` | Onboarding | Personalise Prompto (2 min) |

Plain language works too: *"why isn't this prompt working?"*, *"tighten my system prompt"*, *"review this skill description"*.

## 🎼 The PROMPTO method

| | Dimension | Asks |
|---|---|---|
| **P** | Purpose | Is the goal clear, and would we know a good result? |
| **R** | Role & audience | Who is Claude, and who is the output for? |
| **O** | Outline of context | Does Claude get the background and the *why*? |
| **M** | Materials & examples | Are inputs supplied, separated, and shown by example? |
| **P** | Parameters | Are constraints clear, positive and prioritised? |
| **T** | Target output | Are format, length, structure and tone specified? |
| **O** | Optimised for the model | Does it fit how current models read, and where it runs? |

Dimensions that don't apply are skipped, so a simple question can score 100. Prompto has judgment; it won't invent problems.

## 📦 Install

<details open>
<summary><b>Claude (web, desktop, mobile)</b></summary>

1. Download **[`prompto.zip`](dist/prompto.zip)** (includes onboarding).
2. In Claude, open **Customize → Skills**, click **+**, then **Upload a skill**, and choose the ZIP.
3. Make sure code execution is enabled in **Settings → Capabilities**.
4. Start a chat and say **`prompto setup`**.

Optional: also upload [`prompto-onboarding.zip`](dist/prompto-onboarding.zip) so setup triggers on its own.
</details>

<details>
<summary><b>Claude Code (plugin)</b></summary>

```bash
/plugin marketplace add borderlessismore/prompto-skill
/plugin install prompto@prompto-skill
```
This installs both skills: `prompto` and `prompto-onboarding`.
</details>

<details>
<summary><b>Manual (any Agent Skills-compatible tool)</b></summary>

```bash
git clone https://github.com/borderlessismore/prompto-skill
cp -r prompto-skill/skills/prompto prompto-skill/skills/prompto-onboarding ~/.claude/skills/
```
</details>

## 🧭 Onboarding

Say `prompto setup` and answer four quick multiple-choice questions:

1. What you mostly prompt for (writing, code, research, design, business, teaching, agents)
2. Your comfort level: **new** (explain everything) · **comfortable** · **pro** (terse)
3. What `/prompto` does by default: **fix** · **check** · **deep** · **ask me**
4. The vibe: **playful** · **professional** · **direct**

You get a small **Prompto Profile** block, help saving it (a file in Claude Code, memory, or your Claude preferences), and a first win on one of your own prompts.

## 🗂️ Repo structure

```
prompto-skill/
├── skills/
│   ├── prompto/                 # main skill
│   │   ├── SKILL.md
│   │   ├── references/          # rubric, techniques, output formats, prompt types, onboarding
│   │   └── evals/               # test cases (claude plugin eval format)
│   └── prompto-onboarding/      # onboarding sub-skill
├── examples/                    # real before/after outputs
├── dist/                        # upload-ready ZIPs
├── scripts/                     # build_release.py (validate + package), render_assets.py
├── design/ · assets/            # logo and header
├── marketplace/                 # store listing assets
└── .claude-plugin/              # Claude Code plugin + marketplace manifest
```

## 🧪 Quality

- Frontmatter and structure validated on every push (`scripts/build_release.py --check` in GitHub Actions)
- Test cases in `skills/prompto/evals/` cover the hardest behaviours: not running the prompt under review, honest scoring, contradiction and shouting detection, and treating embedded instructions as text. With Claude Code: `claude plugin eval skills/prompto`
- Progressive disclosure: a lean `SKILL.md`, detail in one-level-deep reference files

## ❓ FAQ

**Does Prompto only work for Claude prompts?** The PROMPTO method works for any AI model, including ChatGPT, Gemini and image tools. Some fine-tuning notes are Claude-specific, and Prompto says when they are.

**Will it run my prompt?** Only when you say so. Reviewing is the default; ▶ *run it* is one word away.

**Is my data sent anywhere?** No. Prompto is just instructions for Claude, with no scripts, network calls or tracking in the skill itself.

## 🤝 Contributing

Ideas, new techniques and test cases are welcome. See [CONTRIBUTING.md](CONTRIBUTING.md).

## 💛 Credits

Created by **Bo (Boaz)**: designer, educator and builder of tools for creative thinking.
🌐 **[beborderless.io](https://beborderless.io/)**

Also by Bo: [Omni](https://github.com/borderlessismore/omni-skill), cross-project search for Claude.

Released under the [MIT License](LICENSE).
