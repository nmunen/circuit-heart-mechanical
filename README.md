# Circuit Heart Mechanical

A Pebble Round 2 watchface with a silver-gray dial, blue hands and a miniature circuit board at six o’clock.

[Install from the Pebble Appstore](https://apps.repebble.com/71cf9fe021e04245955b887a) · [Download the PBW](https://github.com/nmunen/circuit-heart-mechanical/raw/refs/heads/main/circuit-heart-mechanical.pbw)

[Try the live preview](https://nmunen.github.io/circuit-heart-mechanical/?lang=en) to compare all three sizes at your local time.

Choose Small (default), Standard or Large in the watchface settings. Only the circuit window and LEDs change size.

![Small circuit window with binary seconds](preview/gabbro_small.gif) ![Large circuit window with binary seconds](preview/gabbro_large.gif)

The six LEDs show seconds in binary. From left to right, each lit LED adds **32, 16, 8, 4, 2 or 1**. Both previews start at 37 seconds (32 + 4 + 1). At zero, all six lights go dark. The hands stay at 10:10 in the previews so the circuit remains visible.

[Compare all three sizes in a loop](preview/gabbro_sizes.gif) · [See the standard size](preview/gabbro_standard.gif)

## Build

Run `pebble build` in this directory with Pebble SDK 4.44 and the gabbro platform installed. Run `pebble install --emulator gabbro` to try it. The dial bitmap is included. To regenerate it and the sample image on Windows, run `python dial.py` with Pillow, Georgia Regular and Times New Roman installed.

## 日本語

[現在時刻で3サイズを試す](https://nmunen.github.io/circuit-heart-mechanical/?lang=ja) · [Pebble Appstoreからインストール](https://apps.repebble.com/71cf9fe021e04245955b887a)

Pebble Round 2（gabbro）専用のアナログ文字盤です。薄いグレーの文字盤に青い針を合わせ、6時の小窓に電子基板を描きました。

文字盤の設定で基板の小窓を「小」「標準」「大」から選んで保存できます。初期値は小（直径73px）です。[3サイズの比較動画](preview/gabbro_sizes.gif)では5秒ごとに小窓の大きさが切り替わります。実機では選んだサイズのまま表示されます。

下の6灯は左から **32・16・8・4・2・1秒** を表します。点灯した分を足すと現在の秒数になります。たとえば32、4、1の3灯が点灯すると37秒です。毎分0秒ですべて消灯します。
