# How to make a motion graphics reel with one prompt

This is the full process behind my reel: what to install, the prompt I used, what Claude did, and what it cost. You do not need to know how to code or edit.

![Five frames from my reel](images/reel.webp)

| Step | What you do | How often |
|---|---|---|
| [1. Get the tools](#step-1-get-the-tools) | the Claude app, Homebrew, one line in Terminal | once |
| [2. Paste the repo](#step-2-paste-the-repo) | Claude installs the skill | once |
| [3. Write the script](#step-3-write-the-script) | what to say, and what to show in [brackets] | every video |
| [4. The prompt](#step-4-the-prompt) | copy, add your script, send | every video |
| [5. Pick the voice](#step-5-pick-the-voice) | listen to the demos and choose | every video |
| [6. Let Claude build](#step-6-let-claude-build) | wait | every video |
| [7. Watch and fix](#step-7-watch-and-fix) | watch it on your phone, say what to change | every video |

You need a Mac with macOS 13 or newer and a paid Claude plan. I made and tested this on an Apple Silicon Mac (M2).

## Step 1: Get the tools

1. Install the [Claude desktop app](https://code.claude.com/docs/en/desktop-quickstart), sign in, and open the **Code** tab.
2. Install [Homebrew](https://brew.sh): copy the line from that page into the Terminal app and press Return. When it is done, it prints a few lines called **Next steps**. Copy and run those too, or Terminal will not find `brew`.
3. Run this in Terminal:

```bash
brew install ffmpeg node uv
```

`ffmpeg` handles video and sound, `node` runs the renderer, and `uv` sets up Python.

4. Quit the Claude app and open it again, so it can see the new tools.

## Step 2: Paste the repo

In the Code tab, start a session on your Mac and paste this:

```text
Install this Claude Code skill for me: https://github.com/ManthanChokshi/narrated-motion-graphics
Clone it to ~/.claude/skills/narrated-motion-graphics, then run the install.sh inside it.
If something is missing, tell me in plain words what to do. Tell me when it is ready.
```

Claude may ask before it runs a command. Read it and allow it. When Claude says it is ready, open a **new** session and type `/narrated-motion-graphics`. If it shows up, the skill is installed.

## Step 3: Write the script

There are only two kinds of lines:

- **Plain lines** are what the voice says.
- **[Lines in brackets]** are what people see.

```text
[cut: blurred GitHub page]
A free GitHub repo.
It turns Claude into a motion designer.
```

What works well in this style:

- **Start with your strongest line.** No hello, no intro.
- **Short sentences, one idea in each.** If you can't picture a line, rewrite it.
- **Think in things that can move, grow, break or light up:** a big word, a number, a button, a phone screen, a chart, a line that draws itself.
- **Say what happens, not just what is there.** `[the number spins from 3 to 300]` is better than `[number]`.
- **Watch the length.** My script is 88 words, and the reel is 34.5 seconds long.
- **End on one thing to do.** Follow, comment or visit, not all three.

## Step 4: The prompt

Copy this, put your script at the bottom, and send it in one message.

```text
/narrated-motion-graphics

Make a faceless vertical video (1080x1920) from the script at the end. About 35 seconds.

HOW TO READ MY SCRIPT
Lines in [brackets] are what to show. Never say them and never write them on screen.
Every other line is spoken, word for word.

PICTURE
Loud style: black background, neon green accent, huge type, fast cuts. Build a new scene for every [bracket].
Draw everything in code. Do not pay for pictures.

VOICE
Use my ElevenLabs account. Open the file where I paste my API key. Tell me the cost, then send me 6 short voice demos that read my first lines, and wait until I pick one.

BEFORE YOU SAY IT IS DONE
Check that every word of the script is said and shown, that no text sits under the app's buttons, and that no frame has gaps or flashes.
Then give me the final MP4.

SCRIPT
[what people see]
What the voice says.

[what people see]
What the voice says.
```

**Change it to fit you:**

- **Another look.** Swap the first PICTURE line for: `Soft style: warm paper background, calm, words that blur in.` Or keep the loud style and name your own colour, like `accent #ff5a1f`.
- **A wide video for YouTube.** Say `wide 1920x1080` instead of `vertical (1080x1920)`.
- **Your own voice, for free.** Record the script on your phone and send the file to your Mac. Replace the VOICE part with: `Use my recording: ~/Desktop/voice.m4a`
- **No voice yet.** Replace it with: `No voice yet. Build it silent with draft timing. I will add a voice later.`
- **You want to approve each step.** Add: `Show me the storyboard and wait for my OK. Then show me a still of every scene and wait again.`

### My real prompt

This is what I sent. I asked for two styles in one message, so this is the part for this style, with the spelling cleaned up.

```text
[visual: this reel playing inside a Claude window]
Claude made this entire video from one prompt.
I never opened an editing app.

[cut: empty timeline, big red X]
Every cut you're watching is code.
Even this caption.

[visual: caption freezes, its HTML appears behind it]
But Claude can't do this out of the box.
It's missing one thing.

[cut: blurred GitHub page]
A free GitHub repo.
It turns Claude into a motion designer.

[visual: prompt typing, then scenes snapping in]
I paste the repo, then describe the video.
Claude writes the scenes, animates them, and renders the file.

[cut: finished MP4 drops on screen]
But the wrong prompt gives you ugly slides.
Mine gave you this.

[visual: comment box, "ANYTHING" typing itself]
Comment anything and I'll send the repo, prompt, and full process.

This was the script. Now make this into a faceless video with /narrated-motion-graphics

For the voice, use my paid ElevenLabs account. Open the file where I have to paste the API key, then send me demo voices to hear, and I will say which one to use.
```

After that I sent one more message, to pick the voice: "Use Liam". The prompt at the top of this step is the better one to copy. It says out loud what Claude had to work out from mine.

## Step 5: Pick the voice

Skip this step if you use your own recording.

1. On [elevenlabs.io](https://elevenlabs.io), open **MCP and API**, then the **API Keys** tab, and make a key. Turn on **Text to Speech** and **Voices (read)**. Copy the key right away: it is shown in full only once.
2. Claude opens a small text file. Paste the key right after `ELEVENLABS_API_KEY=` and press **Cmd+S**.
3. Listen to the demos and answer with the one you like. I picked Liam, the fastest and most energetic of my six.

**Keep the key private.** It belongs in that file and nowhere else. Never paste it into the chat, and never show it on screen.

**Posting for a business?** The free ElevenLabs plan has no commercial licence and asks for credit. Paid plans include one. [Their rules are here](https://elevenlabs.io/docs/help-center/legal/can-i-publish-the-content-i-generate-on-the-platform).

## Step 6: Let Claude build

This is what happens while you wait:

1. **The voice.** Claude records the whole script once and writes down the moment every word starts. Every picture, caption and sound hangs on those moments.
2. **The storyboard.** One row for each line: the words, the picture, how it arrives and how it leaves.
3. **The scenes.** One scene for each part of the script. Type, windows, buttons and light are all drawn in code.
4. **The sound.** Music sits under the voice, and every effect belongs to something that moves.
5. **The checks.** It renders a quick version and looks for text under the app's buttons, gaps at the edge, one-frame flashes and missing words. Then it fixes what it finds.
6. **The final render.** Mine took about a minute and a half on an M2 MacBook Air with 8 GB of memory.

Keep your Mac awake and plugged in. After I picked the voice, Claude needed about an hour for my two reels, this one and one in another style.

The finished file is in `~/reels/<name>/final/`.

## Step 7: Watch and fix

Claude can't hear the video or watch it play. It looks at single frames and measures the sound. So the last check is yours:

1. Send the MP4 to your phone and watch it once with the sound on.
2. Tell Claude what to change, with the time:
   - "At 0:12 the word is cut off on the left. Fix it."
   - "The music is too loud under the voice."
   - "Hold the last screen one second longer."
3. Ask for the final render again.

If your reel promises something in the comments, have that message ready before you post.

## What it cost me

| | |
|---|---|
| The skill | free |
| Claude | my paid Claude plan, with Claude Opus 5.6. A film like this is a long job, so it uses a lot of the plan's limit |
| Six voice demos | 786 ElevenLabs credits |
| The full narration | about 500 ElevenLabs credits, for 502 characters |
| Pictures, music, sounds | nothing |

## Stuck?

The most common problems and their fixes are in the [README](README.md#if-something-goes-wrong). You can also paste the error into Claude and write "fix this".

---

© 2026 ManthanChokshi, all rights reserved. Use the prompts for your own videos as much as you like. If you want to share this guide, please share the link.
