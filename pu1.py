import paho.mqtt.client as mqtt
import json
from datetime import datetime
import time
import random

broker = "localhost"
port = 1883

client = mqtt.Client()
client.connect(broker, port)

def get_random_value(sensor_type):
    if sensor_type == "temperature":
        return round(random.uniform(20.0, 40.0), 2)
    elif sensor_type == "humidity":
        return round(random.uniform(30.0, 90.0), 2)
    elif sensor_type == "hydrogen":
        return round(random.uniform(0.1, 5.0), 3)
    elif sensor_type == "oxymeter":
        return round(random.uniform(85.0, 100.0), 2)
    elif sensor_type == "voltage":
        return round(random.uniform(3.0, 5.0), 2)

def publish_sensor_data():
    while True:
        timestamp = datetime.now().strftime('%Y-%m-%d %H:%M:%S')
        data = {
            "temperature": {
                "timestamp": timestamp,
                "sensor_reading": get_random_value("temperature"),
                "serial_no": "TEM-001"
            },
            "humidity": {
                "timestamp": timestamp,
                "sensor_reading": get_random_value("humidity"),
                "serial_no": "HUM-001"
            },
            "hydrogen": {
                "timestamp": timestamp,
                "sensor_reading": get_random_value("hydrogen"),
                "serial_no": "HYD-001"
            },
            "oxymeter": {
                "timestamp": timestamp,
                "sensor_reading": get_random_value("oxymeter"),
                "serial_no": "OXY-001"
            },
            "voltage": {
                "timestamp": timestamp,
                "sensor_reading": get_random_value("voltage"),
                "serial_no": "VOL-001"
            }
        }

        client.publish("sensor", json.dumps(data))
        print("Published all sensor data:", data)
        time.sleep(60)

publish_sensor_data()
