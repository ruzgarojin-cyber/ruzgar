"""Voice (Kokoro, local) and original procedural music."""
import os, numpy as np, soundfile as sf
SR = 24000
def voice(story, voice_name, speed, synth=None):
    if synth is None:
        from kokoro_onnx import Kokoro
        d = os.environ.get("KOKORO_DIR", "models")
        k = Kokoro(f"{d}/kokoro-v1.0.onnx", f"{d}/voices-v1.0.bin")
        synth = lambda t: k.create(t, voice=voice_name, speed=speed, lang="en-us")[0]
    t, parts, seg = 0.4, [np.zeros(int(.4*SR))], []
    for i, sc in enumerate(story["scenes"]):
        for j, line in enumerate(sc["lines"]):
            a = synth(line); nz = np.where(np.abs(a) > .01)[0]
            if len(nz): a = a[max(0, nz[0]-600): nz[-1]+1800]
            d = len(a)/SR; seg.append(dict(scene=i, text=line, start=t, end=t+d))
            pause = .65 if j == len(sc["lines"])-1 else .2
            parts += [a, np.zeros(int(pause*SR))]; t += d+pause
    parts.append(np.zeros(int(1.2*SR)))
    return np.concatenate(parts).astype(np.float32), seg
CHORDS = {"warm": [[57,60,64],[53,57,60],[48,52,55],[55,59,62]],
          "playful": [[60,64,67],[65,69,72],[67,71,74],[60,64,67]],
          "mystery": [[57,60,64],[56,59,64],[53,57,60],[52,56,59]]}
def mix(v, mood):
    n = len(v); m = np.zeros(n); hz = lambda x: 440*2**((x-69)/12)
    bar = int((2.0 if mood == "playful" else 3.2)*SR)
    for b in range(n//bar+1):
        ch = CHORDS[mood][b % 4]
        for k, note in enumerate(ch+[ch[1]+12]):
            st = b*bar + k*bar//4
            if st >= n: break
            tt = np.arange(min(bar, n-st))/SR
            m[st:st+len(tt)] += np.sin(2*np.pi*hz(note+12)*tt)*np.exp(-3*tt)*.5
        seg_len = min(bar, n-b*bar)
        if seg_len > 0:
            tt = np.arange(seg_len)/SR; env = np.minimum(1, np.minimum(tt/.4, (seg_len/SR-tt)/.4))
            for note in ch: m[b*bar:b*bar+seg_len] += np.sin(2*np.pi*hz(note-12)*tt)*env*.18
    win = int(.15*SR)
    loud = np.convolve((np.abs(v) > .02).astype(float), np.ones(win)/win, "same")
    out = v + m*(.14 - .09*np.clip(loud*2, 0, 1))
    out[-SR:] *= np.linspace(1, 0, min(SR, n))
    return (out/max(1, np.abs(out).max()/.95)).astype(np.float32)
