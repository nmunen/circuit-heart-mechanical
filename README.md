# Circuit Heart Mechanical

A Pebble Round 2 watchface with a silver-gray dial, blue hands and a miniature circuit board at six o’clock.

[Install from the Pebble Appstore](https://apps.repebble.com/71cf9fe021e04245955b887a) · [Download the PBW](https://github.com/nmunen/circuit-heart-mechanical/raw/refs/heads/main/circuit-heart-mechanical.pbw)

Choose Small (default), Standard or Large in the watchface settings. Only the circuit window and LEDs change size.

![Dial at 10:10:37](sample.png) ![Round 2 emulator](screen.png)

The six LEDs show seconds in binary. From left to right, each lit LED adds **32, 16, 8, 4, 2 or 1**. The first image shows 37 seconds (32 + 4 + 1). At zero, all six lights go dark.

![Circuit window sizes from left to right: Small, Standard and Large](sizes.png)

## Build

Run `pebble build` in this directory with Pebble SDK 4.44 and the gabbro platform installed. Run `pebble install --emulator gabbro` to try it. The dial bitmap is included. To regenerate it and the sample image on Windows, run `python dial.py` with Pillow, Georgia Regular and Times New Roman installed.

## 日本語

[Pebble Appstoreからインストール](https://apps.repebble.com/71cf9fe021e04245955b887a)

Pebble Round 2（gabbro）専用のアナログ文字盤です。薄いグレーの文字盤に青い針を合わせ、6時の小窓に電子基板を描きました。

文字盤の設定で基板の小窓を「小」「標準」「大」から選んで保存できます。初期値は小（直径73px）です。

下の6灯は左から **32・16・8・4・2・1秒** を表します。点灯した分を足すと現在の秒数になります。たとえば32、4、1の3灯が点灯すると37秒です。毎分0秒ですべて消灯します。
