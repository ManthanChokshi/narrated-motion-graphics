# Narrated Motion Graphics

A skill that turns Claude Code into a motion designer. You bring a script. Claude designs and animates every scene in code, times it to the voice, adds music and sounds, and renders a finished video. No editing app.

![Five frames from a finished reel: a Claude window, an empty editor crossed out, a caption with its code behind it, the words Motion Designer, and the end card](images/reel.webp)

**Came here from the reel?** Start with the [step-by-step guide](GUIDE.md), or jump straight to [the prompt](GUIDE.md#step-4-the-prompt).

## The skill at a glance

| | |
|---|---|
| **Name** | `narrated-motion-graphics` |
| **Command** | `/narrated-motion-graphics` |
| **Makes** | Narrated motion graphics videos from a script: vertical 1080x1920 for Reels, TikTok and Shorts, or wide 1920x1080 for YouTube |
| **Looks** | **Loud:** black, a neon accent, huge type, fast cuts, a comet of light that draws and slices. **Soft:** warm paper, words that blur in, glass cards. Or your own look, built from a reference video |
| **You bring** | A script or an idea, and a voice: your own recording, or ElevenLabs |
| **You get** | A finished MP4 with voice, music, sound effects and captions, in `~/reels/<name>/final/` |
| **Cost** | The skill is free. Claude Code needs a paid Claude plan. ElevenLabs is optional and runs on your own account |

## What you need

- A Mac with macOS 13 or newer. I built and tested this on an Apple Silicon Mac (M2).
- Claude Code. The easiest way is the **Code** tab in the [Claude desktop app](https://code.claude.com/docs/en/desktop-quickstart).
- About 5 GB of free disk space. The tools are about 1.2 GB, downloaded once, and renders need some room.
- [Homebrew](https://brew.sh). Its installer ends with a few lines called **Next steps**: run those too. Then run this in Terminal, and quit and reopen the Claude app:

```bash
brew install ffmpeg node uv
```

## Install

**The easy way: paste the repo into Claude Code.**

```text
Install this Claude Code skill for me: https://github.com/ManthanChokshi/narrated-motion-graphics
Clone it to ~/.claude/skills/narrated-motion-graphics, then run the install.sh inside it.
If something is missing, tell me in plain words what to do. Tell me when it is ready.
```

**Or do it yourself in Terminal.**

```bash
git clone https://github.com/ManthanChokshi/narrated-motion-graphics ~/.claude/skills/narrated-motion-graphics
```

```bash
~/.claude/skills/narrated-motion-graphics/install.sh
```

Then open a **new** Claude Code session on your Mac (a local session, not a cloud one) and type `/narrated-motion-graphics`. If it shows up, you are ready.

## How to use it

**Say the size, the look and the length.** Without them the skill makes a wide video of about a minute, and asks which look you want.

**1. From your own script.** This is how the reel above was made. Write what the voice says, and put what people should see in [brackets]:

```text
/narrated-motion-graphics

Make a faceless vertical video (1080x1920) from this script, about 35 seconds, in the loud style. Build a new scene for every [bracket].

[a phone fills up with unread messages until it cracks]
You get two hundred messages a day.

[one message stays, the rest fall away]
Only one of them matters.
```

The full prompt, ready to copy, is in the [guide](GUIDE.md#step-4-the-prompt).

**2. From just an idea.** Claude writes the script too:

```text
/narrated-motion-graphics

Make a vertical 30 second video in the soft style about why sleep makes you learn faster. Write the script first and show it to me.
```

**3. In a look of your own.**

```text
/narrated-motion-graphics

Build a new style that moves like ~/Desktop/reference.mp4, with my own words and colours. Show me three test moments before you make the whole video.
```

**Then just talk to it:**

- "Show me a still of every scene before you render."
- "At 0:12 the word is cut off on the left. Fix it."
- "Use my brand colour #ff5a1f instead of green."
- "Fewer sound effects, and make the last screen one second longer."

**Making more than one?** Copy `profile.example.md` to `profile.md` and fill in your colours, handle and voice. Claude reads it before every video.

## What is inside

| Part | What it is |
|---|---|
| `SKILL.md` | the instructions Claude follows |
| `styles/` | the two looks, loud and soft, and a blank one to build your own |
| `examples/` | one whole film in each look, to learn from |
| `template/`, `scripts/` | what every new project starts with |
| `motion/` | the motion library: springs, camera moves, motion blur, text animation |
| `reference/` | the craft rules, the sound rules, and known traps |
| `tools/` | speech to text, a phone view, and the final checks |
| `kit/` | 26 sound effects and 4 music beds, made in code and free to use in your videos |
| `docs/` | notes for Claude on the voice, on pictures, and on the part of the screen a phone hides |
| [`GUIDE.md`](GUIDE.md) | the full process, step by step, with the prompt |

## Update or remove

To update, run this line, then run `install.sh` again:

```bash
git -C ~/.claude/skills/narrated-motion-graphics pull
```

To remove it, delete the folder `~/.claude/skills/narrated-motion-graphics`. The Python setup is in `~/.cache/reels-edit`: delete that too if no other skill of yours uses it.

## If something goes wrong

| You see | Do this |
|---|---|
| `/narrated-motion-graphics` does not show up | Open a new local session. Check that the folder is exactly `~/.claude/skills/narrated-motion-graphics` |
| `destination path already exists` | You already have a skill with this name. Move that folder out of `~/.claude/skills`, then clone again |
| `command not found: brew` | Install [Homebrew](https://brew.sh) first. Already did? Run the **Next steps** lines it printed at the end, then open a new Terminal window |
| `missing: ...` from `install.sh` | Run the line it prints under it, then run `install.sh` again |
| The first video is slow to start | It is downloading the renderer and the speech model. That happens once |
| The video came out wide | Say "vertical 1080x1920" in the prompt |
| Claude stops halfway | You may have reached your plan's limit. When it resets, open the same session and type `continue` |

## Credits and licence

This is a changed, standalone version of the `narrated-motion-graphics` skill from [reels-edit](https://github.com/ryansimmpson/reels-edit) by ryansimmpson and contributors. The skill is under the [MIT licence](LICENSE), and their copyright notice stays in it. What was changed, and the licences of the font, the motion code and other parts, are in [NOTICE.md](NOTICE.md).

This page, the [guide](GUIDE.md) and the pictures in `images/` are © 2026 ManthanChokshi, all rights reserved. Use the prompts for your own videos as much as you like. If you want to share the guide, please share the link.
