
import socket
import json
import joblib
import pandas as pd

HOST = "127.0.0.1"
PORT = 5050

# Load trained AI model
model = joblib.load("models/driveguard_model.pkl")

print("DriveGuard AI receiver started!")
print(f"Waiting for sensor data on {HOST}:{PORT}")

features = [
    "engine_temp",
    "rpm",
    "oil_pressure",
    "fuel_rate",
    "vibration"
]

with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as server:
    server.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)
    server.bind((HOST, PORT))
    server.listen()

    while True:
        connection, address = server.accept()

        with connection:
            try:
                received = b""

                while True:
                    chunk = connection.recv(4096)
                    if not chunk:
                        break
                    received += chunk
                    if b"\n" in received:
                        break

                message = received.split(b"\n", 1)[0]
                sensor_data = json.loads(message.decode("utf-8"))

                row = {key: float(sensor_data[key]) for key in features}
                input_data = pd.DataFrame([row])

                prediction = model.predict(input_data)[0]

                print("\nNew sensor readings:", row)

                if prediction == -1:
                    print("ALERT: Unusual sensor pattern detected!")
                else:
                    print("Status: No unusual pattern detected.")

            except Exception as error:
                print("Could not process sensor data:", error)
