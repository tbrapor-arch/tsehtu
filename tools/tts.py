"""Synthetic Taigi voice for the dialogue lines (docs/audio.md, "Synthetic voice").

Model: ga642381/OmniVoice-Taigi-SuiSiann (OmniVoice fine-tuned on the SuíSiann dataset, one Taiwanese speaker).
It reads the lesson's own Tâi-lô, citation tones with their diacritics, and makes the tone changes itself.
Weights and voice are for non-commercial use (LICENSE-CONTENT.md).

  python3 tools/tts.py --missing DIR                    # how many lines have no clip in DIR yet
  python3 tools/tts.py --have DIR --out NEW --shard 0/16 [--minutes 300] [--only 1,2,171]   # make them
  python3 tools/tts.py --clean DIR                      # delete the clips no line uses any more

A clip is named L001-03-<hash of what the voice reads>.mp3: a line whose Tâi-lô is edited no longer matches its
old clip, so it falls back to word by word until the workflow "Lesson voice" has made the new one.
Lesson numbers are the app's: 進修 N = 100 + N, 文學 N = 200 + N.
"""
import argparse
import glob
import hashlib
import json
import os
import re
import subprocess
import sys
import tempfile
import time
import unicodedata
import urllib.request

import yaml

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
VOICE = 'suisiann-1'          # part of the hash: change it to make every clip again
NAME = 'synthetic (SuíSiann, OmniVoice)'
HF = 'https://huggingface.co/'
REPO = HF + 'ga642381/OmniVoice-Taigi-SuiSiann/resolve/034d5c0f22eedcccdc70919f3ceb4b6d79a20eb7/'
CODEC = HF + 'eustlb/higgs-audio-v2-tokenizer/resolve/0e3a9177c2991016b8e5e17d23aa474ee665bef2/'
FILES = {f: REPO + f for f in ('config.json', 'chat_template.jinja', 'tokenizer.json', 'tokenizer_config.json',
                               'ref/ref.json', 'ref/ref.wav', 'model.safetensors')}
FILES.update({'audio_tokenizer/' + f: CODEC + f for f in ('config.json', 'preprocessor_config.json', 'model.safetensors')})
SHA = {'model.safetensors': 'fa28307f876e3ee88b3d38eb9c206f6624c3d0129a3ec32b6f4878b22a6d74a6',
       'audio_tokenizer/model.safetensors': 'fe7c5e8785e0a05833e1bfc3e002ec7f55af21e306b2e7154a448c1f54ccfb0d'}


def spoken(tailo):
    """The line's Tâi-lô as the voice reads it: no quotes or brackets, simple punctuation, NFC."""
    t = unicodedata.normalize('NFC', tailo)
    t = re.sub(r'["“”‘]|(?<!\w)[\'’]|[\'’](?!\w)', '', t)
    t = re.sub(r'\s*[(（]\s*', ', ', t)
    t = re.sub(r'\s*[)）]\s*(?=[,.?!;:]|$)', '', t)
    t = re.sub(r'\s*[)）]\s*', ', ', t)
    t = re.sub(r'\s*…+\s*(?=[,.?!])', '', t)
    t = re.sub(r'\s*(…|;|:(?!\d))\s*', ', ', t)
    t = re.sub(r'^[\s,]+|[\s,]+$', '', re.sub(r'(,\s*)+', ', ', t))
    return re.sub(r'\s+', ' ', t)


def clip(lesson, n, tailo):
    h = hashlib.sha1(f'{VOICE}|{spoken(tailo)}'.encode()).hexdigest()[:8]
    return f'L{lesson:03d}-{n:02d}-{h}.mp3'


def lines():
    """[(clip name, text)] for every dialogue line of the course"""
    out = []
    for folder, base in (('lessons', 0), ('perfectionnement', 100), ('literature', 200)):
        for p in sorted(glob.glob(os.path.join(ROOT, 'course', folder, '[0-9]*.yaml'))):
            y = yaml.safe_load(open(p, encoding='utf-8'))
            for d in y.get('dialogue') or []:
                out.append((clip(base + y['id'], d['n'], d['tailo']), spoken(d['tailo'])))
    return out


def have(folder):
    return set(os.listdir(folder)) if folder and os.path.isdir(folder) else set()


def fetch_model(folder):
    for name, url in FILES.items():
        dst = os.path.join(folder, name)
        if not os.path.exists(dst):
            os.makedirs(os.path.dirname(dst), exist_ok=True)
            for attempt in range(6):
                try:
                    urllib.request.urlretrieve(url, dst + '.part')
                    break
                except OSError as e:      # Hugging Face limits requests per address: wait and try again
                    if attempt == 5:
                        raise
                    print(f'{name}: {e}, waiting', flush=True)
                    time.sleep(60)
            os.replace(dst + '.part', dst)
        if name in SHA:
            h = hashlib.sha256()
            with open(dst, 'rb') as f:
                while b := f.read(1 << 22):
                    h.update(b)
            if h.hexdigest() != SHA[name]:
                sys.exit(f'tts.py: {name} is not the expected file')


def to_mp3(audio, rate, dst):
    import soundfile as sf
    with tempfile.NamedTemporaryFile(suffix='.wav') as w:
        sf.write(w.name, audio, rate, subtype='PCM_16')
        subprocess.run(['ffmpeg', '-v', 'error', '-y', '-i', w.name, '-af', 'loudnorm=I=-18:TP=-2:LRA=9',
                        '-ac', '1', '-ar', '24000', '-c:a', 'libmp3lame', '-b:a', '48k', dst], check=True)


def make(todo, out, model_dir, minutes):
    import torch
    from omnivoice import OmniVoice
    start = time.time()
    fetch_model(model_dir)
    model = OmniVoice.from_pretrained(model_dir, device_map='cpu', dtype=torch.float32)
    ref = json.load(open(os.path.join(model_dir, 'ref/ref.json'), encoding='utf-8'))['tailo']
    os.makedirs(out, exist_ok=True)
    for i, (name, text) in enumerate(todo, 1):
        if time.time() - start > minutes * 60:
            print(f'time limit: {len(todo) - i + 1} lines left for the next run')
            break
        t = time.time()
        for seed in (1234, 1235, 1236):       # a silent clip is tried again with another seed
            torch.manual_seed(seed)
            audio = model.generate(text=text, language='nan', ref_audio=os.path.join(model_dir, 'ref/ref.wav'),
                                   ref_text=ref, denoise=False, num_step=32)[0]
            if abs(audio).max() > 0.05:
                break
        else:
            print(f'{name}: silent three times, skipped: {text}', flush=True)
            continue
        to_mp3(audio, model.sampling_rate, os.path.join(out, name))
        print(f'{i}/{len(todo)} {name} {len(audio) / model.sampling_rate:.1f}s in {time.time() - t:.0f}s  {text}', flush=True)


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument('--missing', metavar='DIR')
    ap.add_argument('--clean', metavar='DIR')
    ap.add_argument('--have', metavar='DIR')
    ap.add_argument('--out', metavar='DIR')
    ap.add_argument('--model', default=os.path.join(ROOT, 'data/raw/tts-model'))
    ap.add_argument('--shard', default='0/1')
    ap.add_argument('--minutes', type=int, default=300)
    ap.add_argument('--only', default='', help='lesson numbers, comma-separated')
    a = ap.parse_args()
    every = lines()
    if a.missing:
        print(sum(n not in have(a.missing) for n, _ in every))
    elif a.clean:
        old = {f for f in have(a.clean) if f.endswith('.mp3')} - {n for n, _ in every}
        for f in old:
            os.remove(os.path.join(a.clean, f))
        print(f'{len(old)} old clips deleted')
    elif a.out:
        only = {int(x) for x in a.only.split(',') if x}
        i, n = map(int, a.shard.split('/'))
        done = have(a.have) | have(a.out)
        todo = [x for x in every if x[0] not in done and (not only or int(x[0][1:4]) in only)][i::n]
        if todo:
            make(todo, a.out, a.model, a.minutes)
    else:
        ap.print_help()


if __name__ == '__main__':
    main()
