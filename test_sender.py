
import socket
import json
sensor_data = {
    "engine_temp": 130,
    "rpm": 2500,
    "oil_pressure": 10,
    "fuel_rate": 8,
    "vibration": 8
}

message = json.dumps(sensor_data) + "\n"

with socket.create_connection(("127.0.0.1", 5050)) as client:
    client.sendall(message.encode("utf-8"))

print("Test sensor data sent successfully!")
