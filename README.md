# Circuit Heart Mechanical

A Pebble Round 2 watchface with a silver-gray dial, blue hands and a miniature circuit board at six o’clock.

![Dial at 10:10:37](sample.png) ![Round 2 emulator](screen.png)

[Download v1.2 for Pebble Round 2](https://github.com/nmunen/circuit-heart-mechanical/raw/refs/heads/main/circuit-heart-mechanical.pbw)

The six LEDs show seconds in binary. From left to right, each lit LED adds **32, 16, 8, 4, 2 or 1**. The first image shows 37 seconds (32 + 4 + 1). At zero, all six lights go dark.

## Build

Run `pebble build` in this directory with Pebble SDK 4.44 and the gabbro platform installed. Run `pebble install --emulator gabbro` to try it. The dial bitmap is included. To regenerate it and the sample image on Windows, run `python dial.py` with Pillow, Arial Bold and Times New Roman installed.

## 日本語

Pebble Round 2（gabbro）専用のアナログ文字盤です。薄いグレーの文字盤に青い針を合わせ、6時の小窓に電子基板を描きました。

下の6灯は左から **32・16・8・4・2・1秒** を表します。点灯した分を足すと現在の秒数になります。左の作例は32＋4＋1で37秒、右はエミュレーターの画面です。実機での発色と電池持ちは未確認です。
