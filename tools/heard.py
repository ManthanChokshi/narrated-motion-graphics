#!/usr/bin/env python3
"""Does the sound still say the script? Listens with speech to text and compares every word.

    heard.py <video or audio> <script>

The script is a text file (lines in [brackets] are picture directions and are skipped), a list of timed words
(work/words.json), or a paper film's film.json. With timed words it also reports how far the start times are apart.
"""
import difflib
import json
import pathlib
import re
import subprocess
import sys
import tempfile

if len(sys.argv) != 3:
    sys.exit(__doc__)
sound, script = sys.argv[1], pathlib.Path(sys.argv[2])


def words_of(path):
    """[(word, start or None), ...]"""
    if path.suffix != ".json":
        text = re.sub(r"\[[^\]]*\]", " ", path.read_text())
        return [(w, None) for w in text.split() if re.search(r"\w", w)]
    data = json.loads(path.read_text())
    if isinstance(data, dict):
        lines = [[c["lead"], c["big"], c["tail"], *c.get("headline", [])] if isinstance(c, dict) else c[1:] for c in data["captions"]]
        return [(w, None) for line in lines for w in " ".join(line).split()]
    return [(x[0], x[1]) if isinstance(x, list) else (x["w"], x["s"]) for x in data]


plain = lambda w: re.sub(r"[^a-z0-9]", "", w.lower())
want = words_of(script)
with tempfile.TemporaryDirectory() as tmp:
    out = pathlib.Path(tmp) / "heard.json"
    tool = pathlib.Path(__file__).resolve().parent / "transcribe.py"
    r = subprocess.run([sys.executable, str(tool), sound, "-o", str(out)], capture_output=True, text=True)
    if not out.exists():
        sys.exit("speech to text gave nothing:\n" + (r.stderr or r.stdout)[-600:])
    got = json.loads(out.read_text())
match = difflib.SequenceMatcher(None, [plain(w) for w, _ in want], [plain(x["w"]) for x in got], autojunk=False)
blocks = match.get_matching_blocks()
print(f"{len(want)} script words, {len(got)} heard, {sum(m.size for m in blocks)} the same")
for op, a, b, c, d in match.get_opcodes():
    if op != "equal":
        at = got[min(c, len(got) - 1)]["s"] if got else 0
        print(f"  near {at:.2f} s: script says {[w for w, _ in want[a:b]]}, heard {[x['w'] for x in got[c:d]]}")
gaps = [abs(want[m.a + k][1] - got[m.b + k]["s"]) for m in blocks for k in range(m.size) if want[m.a + k][1] is not None]
if gaps:
    print(f"start times: largest difference {max(gaps):.2f} s, average {sum(gaps) / len(gaps):.3f} s")
