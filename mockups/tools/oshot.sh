# usage: platform pbw tag types... ; one shot per font type
S=/tmp/claude-0/s/257296309176/scratchpad; p=$1; pbw=$2; tag=$3; shift 3; PY=/root/.local/share/uv/tools/pebble-tool/bin/python; K=/home/user/yourstyle/build/js/message_keys.json
rm -f /tmp/pb-emulator.json; rm -rf /root/.local/share/pebble-sdk/4.44/$p
timeout 40 pebble install --emulator $p --vnc $pbw 2>&1 | tail -1; sleep 1; timeout 8 pebble emu-steps 8642 --emulator $p --vnc >/dev/null 2>&1
snd(){ $PY $S/send_$p.py $K "$@" | grep -v "'ack'"; }
snd hourlength=0 minslength=0 hourbalancelength=0 minsbalancelength=0 showcenterhub=0 shownumbers=0 showhourmark=0 showminsmark=0 date=1 datesize=s1 dateposdegree=270 datepositionrim=60 datetextcolor=0 datebackcolor=0xFFFFFF datebordercolor=0 showsteps=1 stepssize=s1 stepsposdegree=180 stepspositionrim=50 stepsbar=1 battery=1 battstyle=s2 battsize=s1 battposdegree=0 battpositionrim=90 battcolor=0 battbackcolor=0xFFFFFF battbordercolor=0 showweather=1 weatherposdegree=0 weatherpositionrim=35 shownotif=1 notifposdegree=90 notifpositionrim=60 notifsize=s1 showalarm=1 dateweekday=0
snd weathercond=2 weatherhi=12 weatherlo=-4; snd notifcount=${NC:-12}
for t in "$@"; do [ $t = 0 ] || snd othernumbertype=s$t; rm -f $S/o_${tag}_$t.png; timeout 10 pebble screenshot --emulator $p --vnc --no-open $S/o_${tag}_$t.png >/dev/null 2>&1; done
for q in $(pgrep -x qemu-pebble); do kill $q; done; pkill -f 'python -m (pypkjs --qemu|websockify)'; sleep 1
