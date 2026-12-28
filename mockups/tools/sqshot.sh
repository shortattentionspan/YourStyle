S=/tmp/claude-0/s/257296309176/scratchpad; p=$1; PY=/root/.local/share/uv/tools/pebble-tool/bin/python; K=/home/user/yourstyle/build/js/message_keys.json
rm -f /tmp/pb-emulator.json; rm -rf /root/.local/share/pebble-sdk/4.44/$p
timeout 40 pebble install --emulator $p --vnc /home/user/yourstyle/build/yourstyle.pbw 2>&1 | tail -1; sleep 1; timeout 8 pebble emu-steps 8642 --emulator $p --vnc >/dev/null 2>&1
snd(){ $PY $S/send_$p.py $K "$@" | grep -v "'ack'"; }
snd hourlength=0 minslength=0 showcenterhub=0 showhourmark=0 showminsmark=0 date=1 dateposdegree=270 datepositionrim=55 datetextcolor=0 datebackcolor=0xFFFFFF datebordercolor=0 showsteps=1 stepsposdegree=180 stepspositionrim=60 stepsbar=1 battery=1 battstyle=s0 battposdegree=0 battpositionrim=60 battcolor=0 battbackcolor=0xFFFFFF battbordercolor=0 bluetooth=1 btalways=1 btposdegree=90 btpositionrim=55 btcolor=0xFFFFFF btbackcolor=0x0055FF btbordercolor=0
for z in 0 1 2; do snd dateshape=s2 btshape=s2 battshape=s2 stepsshape=s2 datesize=s$z btsize=s$z battsize=s$z stepssize=s$z; timeout 10 pebble screenshot --emulator $p --vnc --no-open $S/q_${p}_$z.png >/dev/null 2>&1; done
snd dateshape=s1 btshape=s1 battshape=s1 stepsshape=s1 datesize=s1 btsize=s1 battsize=s1 stepssize=s1; timeout 10 pebble screenshot --emulator $p --vnc --no-open $S/q_${p}_3.png >/dev/null 2>&1
for q in $(pgrep -x qemu-pebble); do kill $q; done; pkill -f 'python -m (pypkjs --qemu|websockify)'; sleep 1
