"""Mixer's settings for Eps 4, 7, 8, 10. python3 mix_fix.py NN : writes absolute levels into edl/epNN.json (safe to run again).
Each episode's build script calls this last, so a rebuild keeps the mix. Helper sounds come from v2/plan/make_layers.py (run it from v2/plan)."""
import json, sys
W = "/tmp/claude-0/s/715059960935/scratchpad/s1/"; NN = sys.argv[1]; P = f"{W}edl/ep{NN}.json"; e = json.load(open(P)); shots = {s["name"]: s for s in e["shots"] if "name" in s}
def shot(n, **k): shots[n].update(k)
def line(n, d):
    for l in shots[n]["lines"]: l["db"] = d
def fx(f, s, **k):
    r = [x for x in e["fx"] if x["shot"] == s and x["file"].split("/")[-1].replace(".wav", "") == f]; assert len(r) == 1, (f, s, len(r)); r[0].update(k)
def add(**k):
    if not any(x["file"] == k["file"] and x["shot"] == k["shot"] for x in e["fx"]): e["fx"].append(k)
    else: fx(k["file"].split("/")[-1].replace(".wav", ""), k["shot"], **k)
def cue(f, **k):
    r = [x for x in e["music"] if x["file"].split("/")[-1] == f]; assert len(r) == 1, f; r[0].update(k)

if NN == "04":
    fx("ep04_bang", "bang", db=-3.4)                              # same loudness after the limiter, the rest of the film comes up
    shot("sleeper", gain=-5); shot("jacket", gain=-7); shot("collar", gain=-7); shot("ridge", gain=-5)
    shot("boot", aud=["../edl/ep04_bootaud", .5])                 # the clip's own drone (108 / 216 Hz) notched under the title lute
    add(file="edl/ep04_heart_mid.wav", shot="ridge", offset=0, db=-16, dur=7.5, fin=.01, fout=.01)      # heartbeat overtones for phones
if NN == "07":
    e["lufs"] = -17.9
    for n in ("stop", "iknow", "mother", "came"): line(n, -4)
    line("eating", -2)
    cue("n_ep07_hunt", db=-6.5); shot("hooves", gain=-5); shot("palms", gain=-1); shot("leap", gain=0); shot("gallop", gain=1); shot("bare", gain=-7); shot("press", gain=0); shot("flash", gain=1)
    fx("shovel_earth", "dig", db=-6); fx("shovel_earth_2", "dig", db=-8); fx("sub_impact", "dig", db=-12)      # one needle peak here held the whole film down
    fx("barn_fire_near", "flash", db=-9); fx("splash_heavy", "leap", db=-7); fx("sub_impact", "leap", db=-10); fx("drum_low", "catch", db=-8)
    for x in e["fx"]:                                             # the slap squeezed: loud by body, not by one needle peak
        if "wrist" in x["file"]: x.update(file="edl/ep07_wrist2.wav", db=-7)
if NN == "08":
    cue("n_ep08_walk", db=-5.5); cue("n_ep08_hunt", db=.5); cue("n_ep08_lift", db=-2); shot("fall", gain=4); shot("looksup", gain=-4)
    fx("sub_impact", "fall", db=-13)
    for x in e["fx"]:                                             # the fall squeezed: loud by body, not by peaks
        if x["shot"] == "fall" and ("body_slam" in x["file"] or "ep08_fall" in x["file"]): x.update(file="edl/ep08_fall.wav", db=-5)
    fx("punch_jaw", "punch", db=-5); fx("hit_big", "punch", db=-9); fx("punch_jaw_2", "punch", db=-4); fx("slam_big", "slam", db=-5); fx("drum_low_2", "looksup", db=-11)
    fx("sub_impact_2", "gate", offset=1.02, **{"in": .02})         # the file starts with a hard step (a click): the 10 ms fade now sits on it
    add(file="edl/ep08_heart_mid.wav", shot="heads", offset=0, db=-14, dur=3.9, fin=.2, fout=.1)
if NN == "10":
    fx("ep10_engine", "engine", db=-8.5)
    for x in e["fx"]:                                             # the landing squeezed: loud by body, not by peaks
        if "ep10_land" in x["file"]: x.update(file="edl/ep10_land2.wav", db=-6)
    fx("sub_impact", "lands", db=-15); shot("lands", gain=2)
    fx("whistle_two_near_2", "twonotes", db=-16); shot("saddle", gain=-4)
    for o in shots["sack"]["over"]: o.update(line=True, db=-3)     # "God keep you.": was 8-10 dB under the other lines
    fx("wind_silence", "twonotes", offset=-.6, dur=9.6, fin=.6); fx("wind_silence", "ride", dur=13.7)      # two 80 ms holes of pure zero
    m = [c for c in e["music"] if "ep10_ride" in c["file"] and "rider" not in c["file"]]; assert len(m) == 1; m[0].update(file="edl/ep10_ride_mono", db=-2.7)
json.dump(e, open(P, "w"), indent=0 if NN == "04" else 1, ensure_ascii=False); print("mix settings written", NN)
