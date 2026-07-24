import paho.mqtt.client as mqtt
from time import sleep
import json

broker = "broker.hivemq.com"
port = 1883
topic = "schlafzimmer/sensoren/temp"

client = mqtt.Client()
client.connect(broker,port)

print("Verbunden")

#client.publish(topic,"Hello From Python12")

client.publish(topic,json.dumps({"user":"anonym", "msg":"Hello from app"}), retain=True)

sleep(0.5)
client.disconnect()