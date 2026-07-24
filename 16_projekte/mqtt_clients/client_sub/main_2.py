import paho.mqtt.client as mqtt
#from time import sleep
import json

"msg = schlafzimmer/sensoren/temp Please let me Fix ur Computer <3"
#bbq/u29/dpl/msg (topic)

def on_message(client, userdata, msg):
    print(msg.topic)
    #print(msg.payload.decode())
    try: 
        payload = json.loads(msg.payload.decode())
        print(payload)
    except:
        print(msg.payload.decode())



def on_connect(client, userdata,flags, rc):
    if rc == 0: print ("Connection successful")
    elif rc == 1: print("Connection refused incorrect protocol version")
    elif rc == 2: print("Connection refused invalid client identifier")
    elif rc == 3: print("Connection refused server unavailable")
    elif rc == 4: print("Connection refused bad username or password")
    elif rc == 5: print("Connection refused not authorised")

def on_disconnect(client, userdata,rc):
    print("Disconnected!")

broker = "broker.hivemq.com"
port = 1883
topic = "schlafzimmer/sensoren/+"

client = mqtt.Client()
client.on_connect = on_connect
client.on_disconnect = on_disconnect
client.on_message = on_message
client.connect(broker,port)

client.subscribe(topic)

# client.subscribe((topic,0))

# client.subscribe([(topic,0),(topic1,1),(topic2,2)])

client.loop_forever()