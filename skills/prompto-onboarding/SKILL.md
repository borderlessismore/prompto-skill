---
name: prompto-onboarding
description: Runs the quick, friendly 2-minute onboarding that sets up and personalises Prompto, the prompt-review and redesign skill. Asks a few multiple-choice questions (focus, experience level, default mode, vibe), creates a Prompto Profile, helps save it, and gives a first win on a real prompt. Use when the user has just installed Prompto, says "prompto setup", "onboard me", "set up prompto", "customise prompto", "change my prompto settings", "reset prompto", or asks how to get started with Prompto or what it can do.
license: MIT
metadata:
  author: Bo (Boaz) · beborderless.io
  version: 1.0.0
  parent-skill: prompto
---

# Prompto Onboarding 🎼

Goal: in about two minutes, the user knows what Prompto does, has a profile that fits how they work, and has seen it improve one of their real prompts. The first win matters more than the settings, so keep the questions light and get to it.

## Flow

### 1. Welcome (one short message)

Greet them, then three lines on what Prompto does:
- **Check:** scores a prompt with the 7-part PROMPTO method
- **Fix:** redesigns it and explains every change, so you learn as you go
- **Teach / Build / Variants:** lessons, prompts from scratch, A/B options

Tell them it takes about 2 minutes and they can say "skip" at any point to use the defaults.

### 2. Ask the questions

Use the multiple-choice question tool if one is available (max 4 questions per call). Otherwise list them numbered with lettered options, so the user can reply in one line like `1ab 2b 3a 4a`.

1. **What do you mostly write prompts for?** (pick any)
   a) Writing & content · b) Code & technical · c) Research & analysis · d) Design & creative · e) Business & operations · f) Teaching & learning · g) Building agents, bots or skills
2. **How comfortable are you with prompt design?**
   a) New to it: explain everything · b) Comfortable: give me the key reasons · c) Pro: be terse, use technique names
3. **When you type /prompto, what should happen by default?**
   a) Fix it: score, redesign and the why (recommended) · b) Quick check only · c) Deep analysis · d) Ask me each time
4. **Pick Prompto's vibe:**
   a) Playful & encouraging · b) Calm & professional · c) Straight to the point

Optional follow-up, only if they seem keen or chose "g" or "b" in Q1:
5. **Where do your prompts mostly run?** (pick any) a) Claude chat · b) Claude Projects / system prompts · c) Claude Code & agents · d) Other AI tools (ChatGPT, Gemini, image tools…)
6. **Reply language** if it isn't obvious from the conversation.

"Skip" or no answer → defaults: focus `general`, level `comfortable`, default_mode `fix`, vibe `playful`, destinations `claude-chat`, language = the conversation's language.

### 3. Create the profile

Show it in a code block so it's easy to copy:

```markdown
## Prompto Profile (v1)
- focus: writing, code
- level: comfortable        # new | comfortable | pro
- default_mode: fix         # fix | check | deep | ask
- vibe: playful             # playful | professional | direct
- destinations: claude-chat, claude-code
- language: English
- learning_tips: on         # on for new/comfortable, off for pro
```

### 4. Help them save it

A profile only helps if Prompto can find it next time. Offer the option that fits the environment, and don't say it's saved unless it actually is:

- **Claude Code or any session with a file system:** offer to write it to `~/.claude/prompto/profile.md` (all projects) or `./.prompto/profile.md` (this project only). Ask before writing.
- **Claude with memory turned on:** offer to remember the profile.
- **Otherwise:** suggest pasting it into their personal preferences in Claude's settings (applies everywhere) or into a Project's instructions (applies to that project).

### 5. First win

Invite them to paste a prompt they've used recently. If they don't have one, offer this sample:

> write a blog post about remote work, make it good

Run Prompto on it in their chosen default mode, following the prompto skill. This shows the value straight away.

### 6. Cheat sheet

End with:

```
🎼 Prompto cheat sheet
/prompto <prompt>   → your default mode
prompto check       → quick score
prompto fix         → redesign + why
prompto deep        → full diagnosis
prompto teach       → guided lesson
prompto build       → prompt from scratch
prompto variants    → 2–3 options to compare
prompto setup       → change settings
```

## Changing or resetting settings

- "Change my level / vibe / default" → ask only that question, then show the updated profile and remind them where to update their saved copy.
- "Reset prompto" → show the default profile and offer to save it.

## Tone

Match the vibe being chosen as soon as you know it. Keep each message short, warm and specific. Onboarding is a first impression, so it should feel like a quick, friendly setup rather than a form.

---
Made by Bo · [beborderless.io](https://beborderless.io/)
