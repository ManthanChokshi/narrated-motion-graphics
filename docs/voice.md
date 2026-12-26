# The voice

The film is timed to the voice, so get the voice first. There are three ways:

| Way | Cost | How |
|---|---|---|
| The person's own recording | free | any audio file, a phone voice memo is fine: one take of the whole script, a quiet room, no music under it |
| ElevenLabs, on their own account | their credits | the steps below |
| No voice yet | free | build the picture on draft times first and add the voice later |

## ElevenLabs, step by step

1. **The key.** It lives in one file on their Mac, `~/.config/reels-edit/.env`, on one line: `ELEVENLABS_API_KEY=`. If the file or the
   line is missing, add the line with nothing after the `=` and make the file owner-only (`chmod 600`). Open it for them with
   `open -e ~/.config/reels-edit/.env`, and let them paste the key and save. Never ask for the key in chat, print it, put it in a
   project file or type it into a command: scripts read it from that file.
   They make the key on elevenlabs.io under **MCP and API**, tab **API Keys**. It needs **Text to Speech** and **Voices (read)**, and
   it is shown in full only once.
2. **Test the key** with `GET https://api.elevenlabs.io/v1/voices` (header `xi-api-key`). That is free, and it lists the voices.
3. **Demos.** Pick five or six voices that suit the script and record only its opening lines with each, about 130 characters. Say the
   cost first: about one credit a character. Bring the demos to the same loudness, number them, say in a few words what each one is
   like, recommend one, and wait for their pick. You can't hear them, so say that too.
4. **The real take.** The whole script in one request keeps the tone even:
   `POST https://api.elevenlabs.io/v1/text-to-speech/<voice id>/with-timestamps?output_format=mp3_44100_128` with
   `{"text": "...", "model_id": "eleven_v4", "voice_settings": {"stability": 0.45, "similarity_boost": 0.8}}`. The sound comes back as
   `audio_base64`. Save every take under its own name and never overwrite one: each new take costs again.
5. **Check it.** `$PY ~/.claude/skills/narrated-motion-graphics/tools/heard.py <take> <script.txt>` listens and compares every word with
   the script. A missing or extra word means a new take. A name spelled another way does not.
6. **Say what it cost** in credits.
