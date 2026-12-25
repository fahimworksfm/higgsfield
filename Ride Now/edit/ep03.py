#!/usr/bin/env python3
"""Ride Now, Episode 3 "Sundown": picture, sound and score from the 30 s setups (EP03_EDL_NOTES.md on main).

    python3 ep03.py --src <clips named by id>.mp4 --mizan <his recorded lines> --clones <converted lines: udoy1, mizan1> --beds <beds> --cues <dir:dir> --out <folder> [picture|sound]

- Mizan speaks with the actor's own recordings, laid on the lips word by word (PATCH); his "get old" line has no full recording and is the clip's own
  performance in his cloned voice, as are Udoy's three English lines ("vc/...").
- Fahim never says Mizan's name: his line runs on over Mizan's silent smile and stops after "you" (creator's approved cut).
- The generator put music into some clips; those shots take their sound from a clean stretch elsewhere ("aud").
- One title card, at the end. Subtitles only on Bangla.
"""
import argparse, json, shutil, sys
from pathlib import Path
import numpy as np
sys.path.insert(0, str(Path(__file__).resolve().parent))
import ep02_assemble as A
import cinematic as C
from ep02_sound import SR, S, db, amp, dec, put, ramp, bed_loop

A.HUM = {}
FACE = "curves=all='0/0 0.12/0.17 0.5/0.56 1/1'"                                                   # Mizan against the sun
GOLD = "colorbalance=rm=.05:bm=-.05:gm=-.015:rh=.09:gh=-.03:bh=-.06,selectivecolor=blues=-.35 .02 .3 0:cyans=-.3 .02 .25 0"   # blue-sky clips into the sunset
MZ = "curves=all='0/0 0.15/0.18 0.5/0.54 1/1',colorbalance=rs=.02:rm=.04:bm=-.05,selectivecolor=cyans=-.25 0 .15 0:blues=-.2 0 .15 0"
RUST = "colorbalance=rm=-.02:bm=.01,eq=saturation=0.92"                                            # the second fight leans red
LIFT = "curves=all='0/0 0.15/0.2 0.5/0.55 1/1'"
DUSK = "curves=all='0/0 0.12/0.17 0.5/0.56 1/1'"
FDUSK = "curves=all='0/0 0.12/0.18 0.5/0.59 1/1',colorbalance=rm=.03:bm=-.03,selectivecolor=cyans=-.15 .05 .1 .15"
STORM = "colorbalance=rh=-.05:bh=.05,curves=all='0/0 0.12/0.16 0.7/0.6 1/0.78'"                    # its bright gap is not a second sunset
SHIP = "eq=saturation=0.8:contrast=0.97,colorbalance=rm=.03:bm=-.03"
WARMSKIN = "eq=saturation=0.95"

SHOTS = [
    # the valley
    ("A1_across_the_grass", "4e0d7a96", 1.5, 6.6, {"fin": 16, "grade": "colorbalance=rm=.03:gm=.01:bm=-.03,eq=gamma=1.08:saturation=1.08", "aud": ("dabdf1cd", 0.6)}),
    ("A2_silhouette", "622c4d8c", 11.4, 14.2, {"crush": True, "aud": ("dabdf1cd", 4.6)}),
    ("A3_greeting", "622c4d8c", 17.8, 22.8, {"grade": FACE, "subs": [(1.1, 2.75, "Peace be upon you, Udoy."), (3.7, 4.9, "How have you been?")]}),
    ("U1_no_answer", "74bacf13", 0.0, 2.0, {"grade": GOLD}),
    ("A4_sums", "622c4d8c", 25.6, 28.9, {"grade": FACE}),
    ("B1_somebody_had_to", "74bacf13", 2.0, 3.5, {"grade": GOLD}),
    ("B2_of_mine_a", "74bacf13", 3.65, 4.75, {"grade": GOLD, "zoom": 1.08, "anchor": "tr"}),
    ("B2x_saddlebag", "42e27597", 23.9, 25.0, {"aud": ("74bacf13", 4.75)}),
    ("B2_of_mine_b", "74bacf13", 5.85, 9.9, {"grade": GOLD, "zoom": 1.08, "anchor": "tr"}),
    ("B3_mouth_blocked", "74bacf13", 10.9, 13.8, {"grade": GOLD}),
    ("B4_dont", "74bacf13", 14.6, 16.9, {"grade": GOLD}),
    ("G1_belt_off", "cef22f07", 0.5, 3.4, {}),
    ("B5_rakib_reins", "49864a79", 0.7, 3.4, {"grade": LIFT, "aud": ("74bacf13", 17.2)}),
    # the fight: no music until "Enough"
    ("C1_charge", "49864a79", 4.9, 7.5, {"aud": ("dabdf1cd", 0.8)}),
    ("C2_punch", "49864a79", 8.35, 8.95, {"zoom": 1.62, "anchor": "tr", "aud": ("dabdf1cd", 3.4)}),
    ("C2x_hat", "dabdf1cd", 24.02, 24.4, {}),
    ("C3_lip", "49864a79", 11.7, 15.0, {"grade": GOLD, "aud": ("74e4fa90", 24.9)}),
    ("C4_hat_on", "49864a79", 16.4, 19.4, {"grade": GOLD, "aud": ("49864a79", 16.4)}),
    ("C5_tackle", "49864a79", 20.4, 23.0, {}),
    ("C6_rakib_up", "49864a79", 25.1, 28.0, {}),
    ("D1_miss", "74e4fa90", 0.8, 3.1, {"grade": RUST, "aud": ("HP74e4fa90", 0.8)}),
    ("D2_lift", "74e4fa90", 4.7, 8.35, {"grade": RUST}),
    ("D3_slam", "74e4fa90", 9.0, 10.25, {"grade": RUST}),
    ("D4_claw", "74e4fa90", 11.9, 14.0, {}),
    ("F1_fahim_starts", "42e27597", 0.0, 2.0, {}),
    ("G2_hand_on_holster", "cef22f07", 4.4, 7.0, {}),
    ("G3_finger", "cef22f07", 8.8, 11.2, {}),
    ("G4_horses_step", "cef22f07", 12.4, 14.4, {}),
    ("G5_ridge", "dabdf1cd", 16.6, 18.8, {"aud": ("cef22f07", 13.0)}),
    ("F2_fahim_stops", "42e27597", 2.0, 3.9, {}),
    ("G6_hand_away", "cef22f07", 15.9, 18.3, {}),
    ("D5_fist", "74e4fa90", 15.2, 17.2, {"grade": RUST}),
    ("M1_enough", "9331843c", 0.9, 2.8, {"grade": MZ}),
    ("D6_fist_lowers", "74e4fa90", 18.75, 19.95, {"grade": LIFT}),
    ("R1_on_his_back", "8925bfe1", 0.3, 3.3, {"grade": LIFT}),
    ("D7_told_you", "74e4fa90", 22.1, 24.5, {"grade": LIFT}),
    ("D8_walks_off", "74e4fa90", 24.9, 28.2, {"grade": RUST}),
    ("G7_belt_on", "cef22f07", 25.0, 27.4, {}),
    # after
    ("R2_forehead", "8925bfe1", 4.3, 8.6, {"dis": 8}),
    ("R3_remounts", "8925bfe1", 9.2, 12.7, {}),
    ("H0_standoff", "dabdf1cd", 20.1, 23.4, {"zoom": 1.6, "anchor": "r", "grade": "colorbalance=rm=.04:gm=-.03:rh=.04:gh=-.03,eq=saturation=1.08"}),
    ("M2_bring_the_book", "9331843c", 4.7, 7.8, {"grade": MZ}),
    ("F3_not_going", "42e27597", 8.9, 10.1, {"trail": 1.25}),
    ("M3_get_old", "9331843c", 8.0, 13.6, {"grade": MZ}),
    ("M4_letter_out", "9331843c", 13.8, 16.5, {"grade": MZ}),
    ("M5_reads", "9331843c", 17.5, 20.0, {"grade": MZ, "trail": 2.0, "subs": [(1.8, 2.46, "Amma...")]}),
    ("U2_hears_it", "42e27597", 4.2, 7.4, {"subs": [(0.0, 1.6, "...my salaam to you.")]}),
    ("M6_same_door", "9331843c", 22.2, 25.0, {"grade": MZ, "trail": 1.9}),
    ("U3_ill_go", "42e27597", 12.1, 15.6, {}),
    ("M7_private", "9331843c", 26.8, 29.4, {"grade": MZ, "zoom": 1.15}),
    ("F4_dont_go", "9d1b6b3d", 0.2, 3.7, {"subs": [(0.25, 1.25, "Udoy."), (2.0, 3.2, "Don't go.")]}),
    ("U4_close_the_book", "42e27597", 20.0, 23.3, {}),
    ("R4_gamchha", "8925bfe1", 13.3, 17.7, {}),
    ("U5_small_smile", "8925bfe1", 18.7, 21.4, {}),
    ("U6_breath", "8925bfe1", 22.0, 25.2, {"grade": WARMSKIN}),
    ("U7_chestnut", "42e27597", 26.2, 27.8, {"trail": 0.5}),
    ("H1_rides_away", "9d1b6b3d", 4.3, 9.6, {"aud": ("dabdf1cd", 2.0)}),
    ("H2_hand_closes", "dabdf1cd", 8.0, 11.4, {}),
    ("H3_last_sun", "dabdf1cd", 12.1, 15.8, {"grade": LIFT, "aud": ("dabdf1cd", 4.2), "fout": 30, "trail": 0.6}),
    ("BLACK1", "black", 0, 1.3, {}),
    # dusk, and the photograph
    ("K1_two_left", "9d1b6b3d", 10.0, 13.7, {"grade": DUSK, "aud": ("bb5c3931", 0.3), "fin": 18}),
    ("K2_oilcloth", "9d1b6b3d", 14.1, 16.7, {"grade": DUSK, "aud": ("bb5c3931", 22.4)}),
    ("K3_photograph", "9d1b6b3d", 17.0, 19.3, {"grade": DUSK, "aud": ("bb5c3931", 23.0), "dis": 14}),
    ("S1_jacket_offered", "11ebad6b", 5.0, 8.6, {"grade": SHIP}),
    ("S2_he_smiles", "11ebad6b", 9.4, 12.6, {"grade": SHIP}),
    ("S3_collar", "11ebad6b", 14.0, 16.4, {"grade": SHIP}),
    ("S4_now_a_clerk", "11ebad6b", 18.1, 21.2, {"grade": SHIP, "subs": [(0.55, 2.3, "Now you're a clerk.")]}),
    ("S5_spectacles", "11ebad6b", 22.9, 25.5, {"grade": SHIP}),
    ("S6_the_boy", "3c069c80", 0.4, 3.2, {"grade": SHIP}),
    ("S7_fahim_softens", "3c069c80", 4.8, 7.6, {"grade": SHIP}),
    ("S8_ektara", "3c069c80", 8.4, 10.7, {"grade": SHIP}),
    ("S9_boy_smiles", "3c069c80", 12.6, 16.1, {"grade": SHIP}),
    ("S10_with_us", "3c069c80", 17.6, 21.7, {"grade": SHIP, "subs": [(3.05, 4.0, "Come. With us.")]}),
    ("S11_lens_cap", "11ebad6b", 26.6, 29.2, {"grade": SHIP, "aud": ("3c069c80", 13.5), "dis": 10}),
    ("K4_the_boys_face", "9d1b6b3d", 19.3, 21.5, {"grade": DUSK, "aud": ("bb5c3931", 23.0)}),
    ("K5_fahim_looks_up", "9d1b6b3d", 21.7, 26.2, {"grade": FDUSK, "aud": ("bb5c3931", 0.3)}),
    ("K6_far_rain", "bb5c3931", 9.7, 12.9, {"grade": STORM}),
    ("K7_two_riders", "9d1b6b3d", 26.5, 30.0, {"grade": DUSK, "aud": ("dabdf1cd", 4.4), "fout": 36, "trail": 0.8}),
    ("BLACK2", "black", 0, 0.8, {}),
    ("END", "card", 0, 7.0, {}),
    ("BLACK3", "black", 0, 1.0, {}),
]

# lines, in clip time: shot, from, to, who
LINES = [("A3_greeting", 18.95, 20.4, "Mizan"), ("A3_greeting", 21.58, 22.25, "Mizan"), ("A4_sums", 26.17, 27.4, "Mizan"),
         ("B1_somebody_had_to", 2.45, 3.3, "Udoy"), ("B2x_saddlebag", 5.3, 5.85, "Mizan"), ("B2_of_mine_b", 5.85, 6.55, "Mizan"), ("B2_of_mine_b", 8.2, 9.6, "Mizan"), ("B4_dont", 16.16, 16.5, "Cutter"),
         ("M1_enough", 1.62, 2.1, "Mizan"), ("D7_told_you", 22.56, 23.0, "Cutter"), ("D7_told_you", 23.76, 23.98, "Cutter"),
         ("M2_bring_the_book", 5.5, 7.5, "Mizan"), ("F3_not_going", 9.6, 10.87, "Fahim"), ("M3_get_old", 9.75, 11.44, "Mizan"),
         ("M3_get_old", 12.01, 13.25, "Mizan"), ("M5_reads", 19.31, 21.3, "Mizan"), ("M6_same_door", 22.44, 24.85, "Mizan"), ("M6_same_door", 25.45, 26.35, "Mizan"),
         ("U3_ill_go", 14.58, 15.0, "Udoy"), ("F4_dont_go", 0.48, 1.4, "Fahim"), ("F4_dont_go", 2.43, 2.95, "Fahim"),
         ("U4_close_the_book", 21.09, 22.38, "Udoy"), ("S4_now_a_clerk", 18.66, 20.2, "Mizan"), ("S10_with_us", 20.7, 21.45, "Fahim")]
SOFT = {"B2x_saddlebag": -24.5, "M5_reads": -22.5, "M6_same_door": -21.5, "U3_ill_go": -21.5, "F4_dont_go": -21.5, "S4_now_a_clerk": -22, "S10_with_us": -22.5, "M1_enough": -19.5}

# Mizan's own recordings: clip -> clean air (from, to), [(hole from, to)], [(file, from, to, clip time, tempo)]
PATCH = {
    "622c4d8c": ((22.6, 23.8), [(18.4, 20.65), (21.4, 22.5), (26.0, 27.6)],
                 [("Mizan_Assalamu_alaikum_kemon_achhis", .10, 1.80, 18.93, 1.07), ("Mizan_Assalamu_alaikum_kemon_achhis", 2.50, 3.45, 21.60, 1.10),
                  ("Mizan_You_still_keep_your_sums", .08, 1.50, 26.20, 1.05)]),
    "74bacf13": ((0.3, 2.2), [(5.1, 6.7), (8.05, 9.75), (2.3, 3.45)],
                 [("vc/udoy1", .52, 1.74, 2.26, 1.0), ("Mizan_Something_of_mine_take1", .07, 1.60, 5.26, 1.14), ("Mizan_Something_of_mine_take1", 2.36, 4.15, 8.17, 1.17)]),
    "9331843c": ((27.5, 29.6), [(9.63, 13.42), (1.5, 2.25), (5.35, 7.65), (19.1, 21.5), (22.25, 23.3), (23.8, 24.9), (25.3, 26.3)],
                 [("vc/mizan1", .53, 4.34, 9.62, 1.0), ("Mizan_Enough_take3", .08, .70, 1.62, 1.0), ("Mizan_Bring_me_the_book", .12, 1.35, 5.47, 1.0), ("Mizan_Bring_me_the_book", 1.87, 2.85, 6.78, 1.18),
                  ("Mizan_Amma_amar_salam_niben", .04, .70, 19.27, 1.0), ("Mizan_Amma_amar_salam_niben", 1.42, 2.75, 20.08, 1.03),
                  ("Mizan_Twelve_years_Same_door_Same_Amma", .08, 1.05, 22.40, 1.12), ("Mizan_Twelve_years_Same_door_Same_Amma", 1.77, 2.90, 23.92, 1.15),
                  ("Mizan_Twelve_years_Same_door_Same_Amma", 3.62, 4.75, 25.42, 1.08)]),
    "42e27597": ((12.4, 14.2), [(14.4, 15.2), (20.95, 22.6)], [("vc/udoy1", 2.47, 3.34, 14.37, 1.0), ("vc/udoy1", 4.07, 5.79, 20.92, 1.0)]),
}
VOICE = "highpass=f=85,equalizer=f=280:t=q:w=1:g=-2,equalizer=f=3000:t=q:w=1.2:g=1.5,lowpass=f=12000"
LEVEL = {"A1_across_the_grass": -3, "C2x_hat": -1, "C3_lip": 3, "C4_hat_on": 3, "C6_rakib_up": 3, "D1_miss": 7, "D2_lift": 2,
         "D4_claw": 4, "G2_hand_on_holster": 3, "G3_finger": 4, "G4_horses_step": 2, "G6_hand_away": 4, "D5_fist": 3, "K6_far_rain": -9, "S1_jacket_offered": -5, "S2_he_smiles": -5, "S3_collar": -5, "S5_spectacles": -5, "S6_the_boy": -5,
         "S7_fahim_softens": -5, "S8_ektara": -5, "S9_boy_smiles": -5, "S11_lens_cap": -5}
BEDS = [("b_prairie", "A1_across_the_grass", "H3_last_sun", -34), ("b_prairie", "K1_two_left", "K3_photograph", -36), ("b_prairie", "K4_the_boys_face", "K7_two_riders", -36)]
LOWS = [("valley", "A1_across_the_grass", "H3_last_sun", -41), ("valley", "K1_two_left", "K7_two_riders", -41)]
THUMPS = ["C1_charge", "C2_punch", "C2x_hat", "C5_tackle", "D3_slam", "G4_horses_step"]
CUES = [  # cue, shot, offset, cue in, until (shot name = its end, or seconds), fade in, fade out, dB
    ("m_valley_t2", "A1_across_the_grass", 0.3, 0.0, "A2_silhouette", 1.5, 2.0, -4),
    ("m_recap_t2", "B4_dont", 1.9, 0.3, "B5_rakib_reins", 0.6, 0.8, -12),
    ("m_quiet_t1", "R1_on_his_back", 1.0, 0.0, "R3_remounts", 2.0, 2.5, -6),
    ("m_far_t2", "M4_letter_out", 0.2, 0.0, "U2_hears_it", 1.5, 2.5, -7),
    ("o5b_brother", "U3_ill_go", 3.1, 0.0, "H3_last_sun", 2.5, 3.5, -5),
    ("m_quiet_t2", "K3_photograph", 0.0, 0.0, 24.0, 1.5, 4.0, -5),
    ("m_far_t1", "S9_boy_smiles", 1.0, 0.0, 15.9, 3.0, 4.0, -6),
    ("m_end_t1", "END", 0.1, 0.0, 7.0, 0.0, 1.6, -5),
]


def tame(x, spans, top=-8.0):
    """Hold the odd shouted peak of a line down, so the whole mix does not have to be quieter for it."""
    n = 240; k = -(-len(x) // n); p = np.abs(np.pad(x, ((0, k * n - len(x)), (0, 0)))).max(1).reshape(k, n).max(1)
    g = np.minimum(1, amp(top) / np.maximum(p, 1e-6)); on = np.zeros(k, bool)
    for s, e in spans: on[max(0, S(s - .1) // n):S(e + .2) // n] = True
    g[~on] = 1; w = np.pad(g, 3, "edge"); g = np.min([w[i:i + k] for i in range(7)], 0)
    g = np.convolve(np.pad(g, 3, "edge"), np.ones(7) / 7, "valid")
    return x * np.interp(np.arange(len(x)), (np.arange(k) + .5) * n, g)[:, None].astype(np.float32)


def sources(a):
    """Sound per clip, in clip time, with the fixes laid in."""
    out = {}
    for k in {s[1] for s in SHOTS} | {s[4]["aud"][0] for s in SHOTS if "aud" in s[4]}:
        if k in ("black", "card"):
            continue
        if k.startswith("HP"):          # the clip's music sits low: keep the grass, the steps and the blow
            x = dec(a.src / f"{k[2:]}.mp4", af="highpass=f=650,highpass=f=650,highpass=f=650")
        else:
            x = dec(a.src / f"{k}.mp4")
        if k in PATCH:
            air, holes, words = PATCH[k]
            n = S(0.05); loop = x[S(air[0]):S(air[1])]
            for p, q in holes:
                b = bed_loop(loop, S(q) - S(p)); b[:n] = b[:n] * ramp(n) + x[S(p):S(p) + n] * ramp(n, False)
                b[-n:] = b[-n:] * ramp(n, False) + x[S(q) - n:S(q)] * ramp(n); x[S(p):S(q)] = b
            for f, p, q, at, tempo in words:
                w = dec(a.clones / f"{f[3:]}.mp3" if f.startswith("vc/") else a.mizan / f"{f}.wav", "-ss", p, "-t", round(q - p, 3), af=f"{VOICE},atempo={tempo}")
                m = S(0.03); w[:m] *= ramp(m); w[-m:] *= ramp(m, False)
                w *= amp(-20.5 - np.percentile([db(w[i:i + 2400]) for i in range(0, len(w) - 2400, 1200)], 70))
                x[S(at):S(at) + len(w)] += w
        if k == "42e27597":             # "...anywhere with you": the name after it is never heard
            y = dec(a.src / f"{k}.mp4", "-ss", 10.735, "-t", 0.07, af="atempo=0.5")
            m = S(0.055); y = y[:S(0.14)]; y[-m:] *= ramp(m, False)
            air = bed_loop(x[S(8.3):S(9.45)], S(12.0) - S(10.735)); air[:len(y)] += y; x[S(10.735):S(12.0)] = air
        out[k] = x
    return out


def sound(a):
    cut = [{**c, **({"aud": s[4]["aud"]} if "aud" in s[4] else {})} for c, s in zip(json.load(open(a.out / "EP02_cut.json")), SHOTS)]; by = {c["name"]: c for c in cut}; X = sources(a)
    total = S(cut[-1]["end"]); y = np.zeros((total, 2), np.float32); silent = lambda c: c["src"] in ("card", "black")
    speech, lines = [], {}
    for n, s, e, who in LINES:
        c = by[n]; a0 = c["aud"][1] if c.get("aud") else c["in"]; off = c["start"] - a0
        speech.append([round(s + off, 3), round(e + off, 3), who, n]); lines.setdefault(n, []).append((s, e))
        if s < a0 - .02 or e > a0 + c["end"] - c["start"] + c.get("trail", 0) + .02: print("LINE CUT SHORT", n, s, e)
    json.dump(sorted(speech), open(a.out / "speech.json", "w"), indent=1)
    for i, c in enumerate(cut):
        if silent(c): continue
        k, t0 = c.get("aud") or (c["src"], c["in"]); x = X[k]; d = c["end"] - c["start"]
        dis_in, dis_out = (cut[i - 1].get("dis", 0) if i else 0) / 24, c.get("dis", 0) / 24
        hard_in, hard_out = i == 0 or silent(cut[i - 1]), silent(cut[i + 1])
        pre = min(t0, 0 if hard_in or dis_in else 0.10); post = c.get("trail", 0 if hard_out or dis_out else 0.10)
        if c["name"] == "C2x_hat": pre = 0.0
        seg = x[S(t0 - pre):S(t0 + d + post)].copy(); g = np.ones((len(seg), 1), np.float32)
        for s, e in lines.get(c["name"], []):
            v = x[S(s):S(e)]; v = np.percentile([db(v[j:j + 2400]) for j in range(0, max(1, len(v) - 2400), 1200)], 70)
            chg = float(np.clip(SOFT.get(c["name"], -20.0) - v, -9, 9))
            p, q, r = max(0, S(s - .1 - t0 + pre)), min(len(seg), S(e + .1 - t0 + pre)), S(.08)
            env = np.zeros(len(seg)); env[p:q] = chg
            g *= amp(np.convolve(np.pad(env, r, "edge"), np.ones(2 * r + 1) / (2 * r + 1), "valid")[:len(seg)])[:, None]
        if c["name"] in LEVEL and c["name"] not in lines: g *= amp(LEVEL[c["name"]])
        seg *= g
        fi, fo = S(dis_in or max(2 * pre, .012)), S(min(post, .5) if "trail" in c else dis_out or 2 * post or .02)
        seg[:fi] *= ramp(fi); seg[-fo:] *= ramp(fo, False)
        at = S(c["start"] - pre); seg = seg[:total - at]; y[at:at + len(seg)] += seg
    c = by["C1_charge"]                  # his own clip's steps lie under the music: running steps from the next clip's walk through the same grass
    w = dec(a.src / "74e4fa90.mp4", "-ss", 24.9, "-t", 3.2, af="atempo=1.35,volume=8dB"); w = np.concatenate([w, w])[:S(c["end"] - c["start"] + .55)]
    w[:S(.3)] *= ramp(S(.3)); w[-S(.15):] *= ramp(S(.15), False); y[S(c["start"]):S(c["start"]) + len(w)] += w
    y = tame(y, [v[:2] for v in speech])
    keep = C.protect(total, [s[:2] for s in speech])
    y = C.calm(C.weight(C.deharsh(y, keep), keep), keep, -7.0)
    under = np.zeros_like(y)
    for nm in THUMPS: under += C.thumps(y, by[nm]["start"], by[nm]["end"], -6)[0] * (1 - keep)[:, None]

    def lay(x, p, q, n):
        x[:n] *= ramp(n); x[-n:] *= ramp(n, False); under[p:q] += x[:total - p]
    for name, f, l, lv in BEDS:
        p, q = S(by[f]["start"]), min(total, S(by[l]["end"] + .8)); x = C.treat_bed(dec(a.beds / f"{name}.mp3")[S(.5):-S(.5)], far=-12)
        lay(bed_loop(x, q - p) * amp(lv - C.lufs(x)), p, q, S(.8))
    for i, (kind, f, l, lv) in enumerate(LOWS):
        p, q = S(by[f]["start"]), S(by[l]["end"]); x = C.air_low(q - p, kind, 7 + i); lay(x * amp(lv - C.db(x)), p, q, S(2))
    under = C.make_room(under, y, [s[:2] for s in sorted(speech)])
    y = tame(y + under, [v[:2] for v in speech], -7.0); put(a.out / "nomusic.wav", y)
    import score_ep02 as M
    M.CUES = CUES; json.dump(cut, open(a.out / "EP03_cut.json", "w"), indent=1)
    sys.argv = ["x", "--video", str(a.out / "nomusic.wav"), "--cut", str(a.out / "EP03_cut.json"), "--speech", str(a.out / "speech.json"), "--cues", a.cues,
                "--out", str(a.out / "scored.wav"), "--stem", str(a.out / "music.wav")]
    M.main()
    o, r = C.final_bus(dec(a.out / "scored_AUDIO.wav"), -16.2, -1.5, 6.0); put(a.out / "FINAL.wav", o); print("bus", r)


def main():
    ap = argparse.ArgumentParser(); ap.add_argument("what", nargs="?", default="all")
    for k in ("src", "mizan", "clones", "beds", "out"): ap.add_argument(f"--{k}", type=Path, required=True)
    ap.add_argument("--cues", required=True); a = ap.parse_args()
    if a.what in ("all", "picture"):
        shutil.rmtree(a.out / "shots", ignore_errors=True)   # else changed shots would keep their old copy
        A.SHOTS, A.src_path = SHOTS, lambda _, n: a.src / f"{n.replace('HP', '')}.mp4"
        sys.argv = ["x", "--ep2", str(a.src), "--ep1", str(a.src), "--out", str(a.out)]; A.main()
    if a.what in ("all", "sound"): sound(a)


if __name__ == "__main__":
    main()
