# Notices

This skill is a changed, standalone version of `narrated-motion-graphics` from [reels-edit](https://github.com/ryansimmpson/reels-edit)
by ryansimmpson and contributors, MIT. Their copyright notice is in [LICENSE](LICENSE).

**What was changed:** the motion library, sounds, music, speech to text, phone view and picture maker now sit inside this folder, so the
skill works on its own. Added: `install.sh` for this skill only, support for scripts with [picture directions], `docs/voice.md`, and three final
checks (`tools/edges.py`, `tools/blinks.py`, `tools/heard.py`).

These parts keep their own licences.

## Font

| Font | Licence | Copyright | File |
|---|---|---|---|
| Anton | OFL-1.1 | Copyright 2020 The Anton Project Authors (https://github.com/googlefonts/AntonFont.git) | `styles/loud/fonts/Anton-Regular.ttf` |

The full text is in [`styles/loud/fonts/OFL-Anton.txt`](styles/loud/fonts/OFL-Anton.txt).

## Code

`motion/ae-motion.js` includes parts adapted from [motion-kit](https://github.com/hughminhphan/motion-kit) by Hugh Phan, a shader menu from
[OpenMotion](https://github.com/Yuan-ManX/open-motion) by Yuan-ManX, and Dave Hoskins' "Hash without Sine". All MIT, with the texts in
[`motion/licenses/`](motion/licenses/).

## Sounds and music

Made in code by `tools/make_sounds.py`. Free to use in your videos.

## Pictures

The pictures in `images/` are frames from ManthanChokshi's own reel.

## Used, but not included

- [HyperFrames](https://github.com/heygen-com/hyperframes) renders the film (Apache-2.0). It is fetched the first time you use it.
- [GSAP](https://gsap.com) is loaded from a CDN, under its own [standard licence](https://gsap.com/community/standard-license/).

## Names and logos

Product names and logos belong to their owners. This project is not made or endorsed by Anthropic, GitHub, ElevenLabs or HeyGen.
