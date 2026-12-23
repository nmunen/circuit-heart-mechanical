#!/usr/bin/env bash
# Run from the project directory with Pebble SDK 4.44 on PATH.
set -eo pipefail
out="$PWD/build/frames"
release="$PWD/circuit-heart-mechanical.pbw"
test -f "$release"
mkdir -p "$out"
tmp=$(mktemp -d)
cp -r package.json wscript resources src "$tmp/"
cd "$tmp"
# Use a separate test app so the released watchface retains its saved settings.
sed -i 's/38a9ffb2-d0f2-4bca-bc39-2ae3a11f1282/9e42570e-7474-46dc-b5d8-22ed98315dd9/;s/Circuit Heart Mechanical/Circuit Heart GIF/' package.json
sed -i '/static int size_index/i static int demo_seconds;
  /select_size(value->value->int32);/c\  demo_seconds=value->value->int32 % 100; select_size(value->value->int32 / 100); layer_mark_dirty(face);
  /static void draw(Layer.*{/a\  now.tm_hour=10; now.tm_min=10; now.tm_sec=demo_seconds;
' src/c/main.c
pebble build | tail -4
trap 'pebble install --emulator gabbro "$release"' EXIT
pebble install --emulator gabbro
sleep 2
for size in 0 1 2; do
  # 63 is a six-bit lamp test. Only seconds 0-59 enter the animation.
  for seconds in 0 63 37; do
    pebble send-app-message --emulator gabbro --app-uuid 9e42570e-7474-46dc-b5d8-22ed98315dd9 --int "10000=$((size*100+seconds))"
    sleep 0.35
    pebble screenshot --emulator gabbro "$out/$size-$seconds.png" 2>&1 | tail -1
  done
done
