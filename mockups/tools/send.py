import sys,json,uuid,time
from libpebble2.communication import PebbleConnection
from libpebble2.communication.transports.websocket import WebsocketTransport
from libpebble2.services.appmessage import AppMessageService,Int32,CString
keys=json.load(open(sys.argv[1]))
e=json.load(open('/tmp/pb-emulator.json'))['chalk']['4.44']['pypkjs']['port']
c=PebbleConnection(WebsocketTransport('ws://localhost:%d/'%e)); c.connect(); c.run_async()
s=AppMessageService(c); r=[]
s.register_handler('ack',lambda *a:r.append('ack')); s.register_handler('nack',lambda *a:r.append('nack'))
d={}
for kv in sys.argv[2:]:
    k,v=kv.split('='); d[keys[k]]=CString(v[1:]) if v[0]=='s' else Int32(int(v,0))
s.send_message(uuid.UUID('b944d379-5f80-411e-966a-6cbfd7e82dfa'),d); time.sleep(3); print(r)
