"""Encode the emulator's LED states into a looping Pebble Round 2 demo."""
from pathlib import Path
from PIL import Image, ImageChops

root = Path(__file__).resolve().parent
out = root / "preview"
out.mkdir(exist_ok=True)
sizes = [('small', 115, 6, 206), ('standard', 110, 8, 211), ('large', 105, 10, 217)]


def make_frames(index, x, pitch, y):
    def capture(second):
        with Image.open(root / 'build' / 'frames' / f'{index}-{second}.png') as src:
            assert src.size == (260, 260)
            return src.convert('RGB')

    off, on, reference = map(capture, (0, 63, 37))
    cells = []
    for j in range(6):
        cx = x + j * pitch
        box = (cx - pitch//2, y - pitch//2, cx + pitch//2, y + pitch//2)
        assert off.getpixel((cx, y)) != on.getpixel((cx, y))
        cells.append((box, on.crop(box)))
    frames = []
    for sec in range(60):
        frame = off.copy()
        for j, (box, lamp) in enumerate(cells):
            if sec & (32 >> j):
                frame.paste(lamp, box)
        frames.append(frame)
    assert not ImageChops.difference(frames[37], reference).getbbox()
    return frames


def encode(name, sequence):
    frames = [banks[size][sec] for size, sec in sequence]
    dest = out / f'gabbro_{name}.gif'
    frames[0].save(dest, save_all=True, append_images=frames[1:],
                   duration=1000, loop=0, disposal=1, optimize=True)
    with Image.open(dest) as gif:
        assert gif.n_frames == len(sequence) and gif.info['loop'] == 0
        for idx, (size, sec) in enumerate(sequence):
            gif.seek(idx)
            assert gif.info['duration'] == 1000
            decoded = gif.convert('RGB')
            assert not ImageChops.difference(decoded, frames[idx]).getbbox()
            _, x, step, y = sizes[size]
            value = sum(32 >> j for j in range(6)
                        if decoded.getpixel((x+j*step,y)) == banks[size][32 >> j].getpixel((x+j*step,y)))
            assert value == sec
    print(dest.name, len(sequence), dest.stat().st_size)


banks = [make_frames(i, *s[1:]) for i, s in enumerate(sizes)]
for i, (name, *_) in enumerate(sizes):
    encode(name, [(i, (37+t) % 60) for t in range(60)])
encode('sizes', [((t//5) % 3, (37+t) % 60) for t in range(60)])
