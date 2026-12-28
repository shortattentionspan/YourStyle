S=/tmp/claude-0/s/257296309176/scratchpad; p=$1; PY=/root/.local/share/uv/tools/pebble-tool/bin/python; K=/home/user/yourstyle/build/js/message_keys.json
rm -f /tmp/pb-emulator.json; rm -rf /root/.local/share/pebble-sdk/4.44/$p
timeout 40 pebble install --emulator $p --vnc $S/xn/build/xn.pbw 2>&1 | tail -1; sleep 1; timeout 8 pebble emu-steps 8642 --emulator $p --vnc >/dev/null 2>&1
snd(){ $PY $S/send_$p.py $K "$@" | grep -v "'ack'"; }; sh(){ timeout 10 pebble screenshot --emulator $p --vnc --no-open $S/w_${p}_$1.png >/dev/null 2>&1; }
snd hourlength=0 minslength=0 showcenterhub=0 showhourmark=0 showminsmark=0 date=1 dateposdegree=270 datepositionrim=70 datetextcolor=0 datebackcolor=0xFFFFFF datebordercolor=0 showsteps=1 stepsposdegree=180 stepspositionrim=70 stepsbar=1 battery=1 battstyle=s0 battposdegree=0 battpositionrim=90 battcolor=0 battbackcolor=0xFFFFFF battbordercolor=0 bluetooth=1 btalways=1 btposdegree=90 btpositionrim=70 btcolor=0xFFFFFF btbackcolor=0x0055FF btbordercolor=0
snd shownotif=1 notifposdegree=45 notifpositionrim=80 showalarm=1 alarmposdegree=315 alarmpositionrim=80; snd notifcount=5
n=0; for c in "1 0 0" "1 1 1" "2 2 2" "0 0 1"; do set -- $c; snd dateshape=s$2 btshape=s$2 battshape=s$2 stepsshape=s$2 battstyle=s$3 datesize=s$1 btsize=s$1 battsize=s$1 stepssize=s$1 notifsize=s$1 alarmsize=s$1; sh $n; n=$((n+1)); done
for q in $(pgrep -x qemu-pebble); do kill $q; done; pkill -f 'python -m (pypkjs --qemu|websockify)'; sleep 1
