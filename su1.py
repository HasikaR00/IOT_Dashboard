import paho.mqtt.client as mqtt
import mysql.connector
import json

# MySQL connection
conn = mysql.connector.connect(
    host="localhost",
    user="root",
    password="HASIKA10$s",
    database="mqtt_data"
)
cursor = conn.cursor()

def insert_data(table, data):
    query = f"INSERT INTO {table} (timestamp, sensor_reading, serial_no) VALUES (%s, %s, %s)"
    values = (data["timestamp"], data["sensor_reading"], data["serial_no"])
    cursor.execute(query, values)
    conn.commit()

def on_connect(client, userdata, flags, rc):
    print("Connected with result code " + str(rc))
    client.subscribe("sensor")  # Only one topic

def on_message(client, userdata, msg):
    try:
        payload = json.loads(msg.payload.decode())
        table_map = {
            "temperature": "Temperature",
            "humidity": "Humidity",
            "hydrogen": "Hydrogen",
            "oxymeter": "Oxymeter",
            "voltage": "Voltage_Sensor"
        }
        for sensor, data in payload.items():
            if sensor in table_map:
                insert_data(table_map[sensor], data)
                print(f"Inserted into {table_map[sensor]}: {data}")
    except Exception as e:
        print("Error processing message:", e)

client = mqtt.Client()
client.on_connect = on_connect
client.on_message = on_message

client.connect("localhost", 1883, 60)
client.loop_forever()
