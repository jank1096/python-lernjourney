import paho.mqtt.client as mqtt
import json
from datetime import datetime
import os

broker = "broker.hivemq.com"
port = 1883
topic_sub = "bbq/u29/dpl/msg/#"
topic_pub = "bbq/u29/dpl/msg/alkhataib"

def encrypt_msg(msg):
    # ciphertext =""
    # if msg:
    #     for c in msg:
    #         ciphertext += chr(ord(c)+1)
    #     return ciphertext
    return "".join(chr(ord(c) + 1) for c in msg)

def decrypt_msg(msg):
    # plaintext =""
    # if msg:
    #     for c in msg:
    #         plaintext += chr(ord(c)-1)
    #     return plaintext
    return "".join(chr(ord(c) - 1) for c in msg)


def on_message(client, userdata, msg, editElement,position):
    print(msg.topic)
    #print(msg.payload.decode())
    payload = ""
    try: 
        payload = json.loads(msg.payload.decode())
        print(payload)
        dt_object = datetime.fromtimestamp(payload["timestamp"])
        plaintext = payload["msg"]
        if payload.get("encrypted") and payload["encrypted"] == True:
            plaintext = decrypt_msg(plaintext)
            #print(plaintext)
        editElement.insert(position,f"{dt_object.strftime('%Y-%m-%d %H:%M:%S')} - {payload['user']}: {plaintext}\n")
    except Exception as e:
        print(f"Error parsing JSON: {e}") 
        
        payload = msg.payload.decode()
        current_time = datetime.now().strftime('%Y-%m-%d %H:%M:%S')
        editElement.insert(position, f"{current_time} - Unknown: {payload}\n")

def on_connect(client, userdata,flags, rc):
    if rc == 0: print ("Connection successful")
    elif rc == 1: print("Connection refused incorrect protocol version")
    elif rc == 2: print("Connection refused invalid client identifier")
    elif rc == 3: print("Connection refused server unavailable")
    elif rc == 4: print("Connection refused bad username or password")
    elif rc == 5: print("Connection refused not authorised")

def on_disconnect(client, userdata,rc):
    print("Disconnected!")

def on_send(client,user, data):
    client.publish(topic_pub,json.dumps({"timestamp":datetime.now().timestamp(),"user":user, "msg":encrypt_msg(data), "deviceId":os.getlogin(),"encrypted": True}), retain=True)

def connect( editElement,position):
    
    client = mqtt.Client()
    client.on_connect = on_connect
    client.on_disconnect = on_disconnect
    client.on_message = lambda client,userdata,msg : on_message(client,userdata,msg,editElement,position)
    client.connect(broker,port)
    client.subscribe(topic_sub)
    client.loop_start()
    return client



# client.subscribe((topic,0))

# client.subscribe([(topic,0),(topic1,1),(topic2,2)])

