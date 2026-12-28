S=/tmp/claude-0/s/257296309176/scratchpad; p=$1; shift; PY=/root/.local/share/uv/tools/pebble-tool/bin/python; K=/home/user/yourstyle/build/js/message_keys.json
rm -f /tmp/pb-emulator.json; rm -rf /root/.local/share/pebble-sdk/4.44/$p
timeout 40 pebble install --emulator $p --vnc $S/xn/build/xn.pbw 2>&1 | tail -1; sleep 1
for z in "$@"; do $PY $S/send_$p.py $K notifcount=$z | grep -v "'ack'"; timeout 10 pebble screenshot --emulator $p --vnc --no-open $S/s_${p}_$z.png >/dev/null 2>&1; done
for q in $(pgrep -x qemu-pebble); do kill $q; done; pkill -f 'python -m (pypkjs --qemu|websockify)'; sleep 1
