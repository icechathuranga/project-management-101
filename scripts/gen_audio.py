#!/usr/bin/env python3
"""
Generate the podcast MP3s from the scripts in podcast/*.txt using edge-tts.

    python3 scripts/gen_audio.py            # generate any missing/invalid files
    python3 scripts/gen_audio.py --force    # regenerate everything
    python3 scripts/gen_audio.py --voice en-US-AndrewNeural   # try another voice

Default voice matches the sibling course: en-GB-SoniaNeural.
Each file is retried a few times (edge-tts occasionally returns empty audio) and
validated with ffprobe (must be at least a few seconds long).
"""
import asyncio, glob, os, subprocess, sys, time

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
POD = os.path.join(ROOT, "podcast")
VOICE = "en-GB-SoniaNeural"
FORCE = "--force" in sys.argv
if "--voice" in sys.argv:
    VOICE = sys.argv[sys.argv.index("--voice") + 1]

import edge_tts  # noqa: E402

def out_name(script):
    b = os.path.basename(script)
    if b == "intro-script.txt":
        return "00-intro.mp3"
    # episode-NN-script.txt -> episode-NN.mp3
    return b.replace("-script.txt", ".mp3")

def duration(path):
    try:
        r = subprocess.run(
            ["ffprobe", "-v", "error", "-show_entries", "format=duration",
             "-of", "default=noprint_wrappers=1:nokey=1", path],
            capture_output=True, text=True, timeout=30)
        return float(r.stdout.strip())
    except Exception:
        return 0.0

async def synth(text, path):
    c = edge_tts.Communicate(text, VOICE)
    await c.save(path)

def generate(script):
    out = os.path.join(POD, out_name(script))
    if os.path.exists(out) and not FORCE and duration(out) > 5:
        return (out_name(script), duration(out), "skip (exists)")
    with open(script, encoding="utf-8") as f:
        text = f.read().strip()
    for attempt in range(1, 4):
        try:
            if os.path.exists(out):
                os.remove(out)
            asyncio.run(synth(text, out))
            d = duration(out)
            if d > 5:
                return (out_name(script), d, f"ok (try {attempt})")
        except Exception as e:
            last = str(e)
            time.sleep(2 * attempt)
    return (out_name(script), duration(out), f"FAILED: {locals().get('last','short audio')}")

def main():
    scripts = sorted(glob.glob(os.path.join(POD, "*-script.txt")))
    # order: intro first, then episodes
    scripts.sort(key=lambda p: (0 if "intro" in p else 1, p))
    print(f"Voice: {VOICE} · {len(scripts)} scripts\n")
    results = []
    for s in scripts:
        r = generate(s)
        results.append(r)
        print(f"  {r[0]:<20} {r[1]:6.1f}s  {r[2]}")
    bad = [r for r in results if r[2].startswith("FAILED")]
    print(f"\nDone. {len(results)-len(bad)}/{len(results)} valid.")
    if bad:
        print("FAILED:", ", ".join(b[0] for b in bad))
        sys.exit(1)

if __name__ == "__main__":
    main()
