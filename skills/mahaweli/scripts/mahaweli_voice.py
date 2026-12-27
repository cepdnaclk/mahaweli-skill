#!/usr/bin/env python3
"""Voices for mahaweli episodes, using Azure Speech.

Three commands:

  voices   List the Azure voices for English (US, UK), Sinhala and Tamil
           (Sri Lanka), so the cast's voice map can be checked.
  render   Turn a cue sheet (cues.json) into one WAV clip per speech bubble,
           and write timing.json with each clip's start time and length.
  mix      Place the clips at their start times over the MP4 that Motion
           exported, keep Motion's score underneath, and write an .srt file.

The Azure key and region are read from the environment, never from files:

  AZURE_SPEECH_KEY     your Speech resource key
  AZURE_SPEECH_REGION  its region, for example southeastasia

Needs Python 3.8+ and ffmpeg. No other packages.

Use --dry-run with render to make placeholder tones in place of speech, to
test timing and mixing without an Azure key.
"""

import argparse
import array
import json
import math
import os
import subprocess
import sys
import urllib.error
import urllib.request
import wave
from xml.sax.saxutils import escape

RATE = 24000  # Azure riff-24khz-16bit-mono-pcm
FALLBACK = {
    ("si", "F"): "si-LK-ThiliniNeural",
    ("si", "M"): "si-LK-SameeraNeural",
    ("ta", "F"): "ta-LK-SaranyaNeural",
    ("ta", "M"): "ta-LK-KumarNeural",
}
LOCALE = {"si": "si-LK", "ta": "ta-LK"}


def fail(msg):
    sys.exit("mahaweli_voice: " + msg)


def azure_env():
    key = os.environ.get("AZURE_SPEECH_KEY")
    region = os.environ.get("AZURE_SPEECH_REGION")
    if not key or not region:
        fail("set AZURE_SPEECH_KEY and AZURE_SPEECH_REGION in the environment "
             "(never put the key in a file or a chat).")
    return key, region


def http(url, key, data=None, headers=None):
    h = {"Ocp-Apim-Subscription-Key": key, "User-Agent": "mahaweli-voice"}
    h.update(headers or {})
    req = urllib.request.Request(url, data=data, headers=h)
    try:
        with urllib.request.urlopen(req, timeout=60) as r:
            return r.read()
    except urllib.error.HTTPError as e:
        fail(f"Azure said {e.code} {e.reason}: {e.read()[:300]!r}")
    except urllib.error.URLError as e:
        fail(f"could not reach Azure ({e.reason}). Is this machine allowed to "
             f"reach {url.split('/')[2]}?")


# ---------- voices ----------

def cmd_voices(args):
    key, region = azure_env()
    url = f"https://{region}.tts.speech.microsoft.com/cognitiveservices/voices/list"
    voices = json.loads(http(url, key))
    wanted = tuple(args.locales.split(","))
    for v in voices:
        if v["Locale"].startswith(wanted):
            print(f'{v["ShortName"]:28} {v["Gender"]:7} {v["Locale"]}')


# ---------- render ----------

def ssml(text, voice, lang, rate):
    locale = LOCALE.get(lang, voice[:5])
    body = escape(text)
    if rate:
        body = f'<prosody rate="{escape(rate)}">{body}</prosody>'
    return (f'<speak version="1.0" xml:lang="{locale}" '
            f'xmlns="http://www.w3.org/2001/10/synthesis">'
            f'<voice name="{escape(voice)}">{body}</voice></speak>').encode("utf-8")


def tone(seconds):
    n = int(seconds * RATE)
    a = array.array("h", (int(6000 * math.sin(2 * math.pi * 440 * i / RATE)) for i in range(n)))
    return a.tobytes()


def write_wav(path, pcm):
    with wave.open(path, "wb") as w:
        w.setnchannels(1)
        w.setsampwidth(2)
        w.setframerate(RATE)
        w.writeframes(pcm)


def wav_seconds(path):
    with wave.open(path, "rb") as w:
        return w.getnframes() / w.getframerate()


def pick_voice(sheet, cue):
    who = cue["who"]
    entry = sheet["voices"].get(who)
    if entry is None:
        fail(f'no voice for "{who}" in the cue sheet\'s "voices" map')
    lang = cue.get("lang", "en")
    if lang == "en":
        return entry["voice"], lang
    return entry.get(lang) or FALLBACK[(lang, entry.get("gender", "F"))], lang


def cmd_render(args):
    sheet = json.load(open(args.cues, encoding="utf-8"))
    os.makedirs(args.out, exist_ok=True)
    if not args.dry_run:
        key, region = azure_env()
        url = f"https://{region}.tts.speech.microsoft.com/cognitiveservices/v1"
    rate = sheet.get("rate", "")
    gap = float(sheet.get("gap", 0.4))
    t = float(sheet.get("start", 0.0))
    timing = []
    for i, cue in enumerate(sheet["cues"], 1):
        cid = cue.get("id", f"c{i:02d}")
        voice, lang = pick_voice(sheet, cue)
        path = os.path.join(args.out, f"{cid}.wav")
        if args.dry_run:
            words = max(1, len(cue["text"].split()))
            write_wav(path, tone(words / 2.6))
        else:
            data = http(url, key, ssml(cue["text"], voice, lang, rate), {
                "Content-Type": "application/ssml+xml",
                "X-Microsoft-OutputFormat": "riff-24khz-16bit-mono-pcm",
            })
            with open(path, "wb") as f:
                f.write(data)
        dur = wav_seconds(path)
        if "t" in cue:
            start = float(cue["t"])
            if start < t - 0.05:
                print(f"warning: {cid} starts at {start:.2f}s but the line before "
                      f"runs to {t:.2f}s; they will overlap", file=sys.stderr)
        else:
            start = t + float(cue.get("gap_before", gap if timing else 0))
        t = start + dur
        timing.append({"id": cid, "who": cue["who"], "scene": cue.get("scene", ""),
                       "text": cue["text"], "voice": voice, "start": round(start, 2),
                       "seconds": round(dur, 2), "file": os.path.basename(path)})
        print(f"{cid:8} {start:6.2f}s +{dur:5.2f}s  {cue['who']}: {cue['text'][:50]}")
    out = {"episode": sheet.get("episode", ""), "total": round(t + 1.0, 2), "cues": timing}
    with open(os.path.join(args.out, "timing.json"), "w", encoding="utf-8") as f:
        json.dump(out, f, indent=2, ensure_ascii=False)
    print(f"\n{len(timing)} clips, speech ends at {t:.1f}s. "
          f"Wrote {os.path.join(args.out, 'timing.json')}")


# ---------- mix ----------

def srt_time(s):
    ms = int(round(s * 1000))
    h, ms = divmod(ms, 3600000)
    m, ms = divmod(ms, 60000)
    sec, ms = divmod(ms, 1000)
    return f"{h:02d}:{m:02d}:{sec:02d},{ms:03d}"


def has_audio(video):
    r = subprocess.run(["ffprobe", "-v", "error", "-select_streams", "a",
                        "-show_entries", "stream=index", "-of", "csv=p=0", video],
                       capture_output=True, text=True)
    return bool(r.stdout.strip())


def cmd_mix(args):
    timing = json.load(open(args.timing, encoding="utf-8"))
    folder = os.path.dirname(os.path.abspath(args.timing))
    end = max(c["start"] + c["seconds"] for c in timing["cues"]) + 0.5
    track = array.array("h", bytes(2 * int(end * RATE)))
    for c in timing["cues"]:
        with wave.open(os.path.join(folder, c["file"]), "rb") as w:
            if w.getframerate() != RATE or w.getsampwidth() != 2 or w.getnchannels() != 1:
                fail(f'{c["file"]} is not 24 kHz 16-bit mono')
            clip = array.array("h", w.readframes(w.getnframes()))
        off = int(c["start"] * RATE)
        for i, s in enumerate(clip):
            v = track[off + i] + s
            track[off + i] = max(-32768, min(32767, v))
    base = os.path.splitext(args.out)[0]
    speech = base + "-speech.wav"
    write_wav(speech, track.tobytes())

    with open(base + ".srt", "w", encoding="utf-8") as f:
        for n, c in enumerate(timing["cues"], 1):
            f.write(f'{n}\n{srt_time(c["start"])} --> {srt_time(c["start"] + c["seconds"])}\n'
                    f'{c["who"]}: {c["text"]}\n\n')

    if not args.video:
        print(f"Wrote {speech} and {base}.srt (no --video given, so no MP4).")
        return
    cmd = ["ffmpeg", "-y", "-loglevel", "error", "-i", args.video, "-i", speech]
    if has_audio(args.video):
        cmd += ["-filter_complex",
                f"[0:a]volume={args.score}[s];[1:a]volume=1.0[v];"
                f"[s][v]amix=inputs=2:duration=first:normalize=0[a]",
                "-map", "0:v", "-map", "[a]"]
    else:
        cmd += ["-map", "0:v", "-map", "1:a"]
    cmd += ["-c:v", "copy", "-c:a", "aac", "-b:a", "160k", args.out]
    subprocess.run(cmd, check=True)
    print(f"Wrote {args.out}, {base}.srt and {speech}.")


def main():
    p = argparse.ArgumentParser(description=__doc__,
                                formatter_class=argparse.RawDescriptionHelpFormatter)
    sub = p.add_subparsers(dest="cmd", required=True)
    v = sub.add_parser("voices", help="list Azure voices")
    v.add_argument("--locales", default="en-US,en-GB,si-LK,ta-LK")
    r = sub.add_parser("render", help="cue sheet -> clips + timing.json")
    r.add_argument("cues")
    r.add_argument("--out", default="voice")
    r.add_argument("--dry-run", action="store_true", help="placeholder tones, no Azure")
    m = sub.add_parser("mix", help="clips + Motion MP4 -> voiced MP4 + .srt")
    m.add_argument("timing")
    m.add_argument("--video", help="the MP4 exported from Motion")
    m.add_argument("--out", default="episode-voiced.mp4")
    m.add_argument("--score", type=float, default=0.35,
                   help="volume of Motion's score under the voices (0-1)")
    a = p.parse_args()
    {"voices": cmd_voices, "render": cmd_render, "mix": cmd_mix}[a.cmd](a)


if __name__ == "__main__":
    main()
