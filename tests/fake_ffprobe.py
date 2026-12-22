#!/usr/bin/env python3
"""Answers as ffprobe does, with the probe of a real live-sports channel; FAKE_FFPROBE_FAIL names
channels that do not play; FAKE_FFPROBE_SLATE names channels that answer with live-sports'
placeholder picture (fun, 2026-10-27); FAKE_FFPROBE_INTERLACED names channels whose frames are
interlaced (Eleven Sports 1's, as ffprobe read them); FAKE_FFPROBE_429 names channels live-sports
answers 429 (told to wait); FAKE_FFPROBE_LOG is a file every probed url is appended to."""
import os
import sys

if "-h" in sys.argv:
    sys.exit(0)
url = sys.argv[-1]
if os.environ.get("FAKE_FFPROBE_LOG"):
    with open(os.environ["FAKE_FFPROBE_LOG"], "a") as log:
        log.write(url + "\n")
if any(url.endswith("/" + channel) for channel in os.environ.get("FAKE_FFPROBE_429", "").split(",") if channel):
    # As jellyfin-ffmpeg's ffprobe reports live-sports pacing a DaddyLive start (fun, 2026-12-22).
    sys.stderr.write("[http @ 0x55] HTTP error 429 Too Many Requests\n%s: Server returned 4XX Client Error, but not one of 40{0,1,3,4}\n" % url)
    sys.exit(1)
if any(url.endswith("/" + channel) for channel in os.environ.get("FAKE_FFPROBE_FAIL", "").split(",") if channel):
    sys.stderr.write("%s: Server returned 503 Service Unavailable\n" % url)
    sys.exit(1)
here = os.path.dirname(os.path.abspath(__file__))
if any("frame=" in arg for arg in sys.argv):
    interlaced = any(url.endswith("/" + channel) for channel in os.environ.get("FAKE_FFPROBE_INTERLACED", "").split(",") if channel)
    name = "frames-interlaced-eleven-sports-1.json" if interlaced else "frames-progressive-sport-2-cz.json"
    with open(os.path.join(here, "fixtures", name)) as handle:
        sys.stdout.write(handle.read())
    sys.exit(0)
slate = any(url.endswith("/" + channel) for channel in os.environ.get("FAKE_FFPROBE_SLATE", "").split(",") if channel)
fixture = "probe-slate-cv-2897253.json" if slate else "probe-dm-sky-sports-racing.json"
with open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "fixtures", fixture)) as handle:
    sys.stdout.write(handle.read())
