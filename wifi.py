import subprocess
import time
import sqlite3
import datetime
import sqlite3

conn = sqlite3.connect('wifi.db')
conn.execute(""" CREATE TABLE IF NOT EXISTS pings (
                 id INTEGER PRIMARY KEY AUTOINCREMENT,
                 timestamp TEXT,
                 latency_ms REAL,
                 packet_loss_pct REAL,
                 success INTEGER)
""")
conn.commit()
print("table ready")
print("Connected")

def ping_once(host):
    result = subprocess.run(["ping", "-c", "1", "8.8.8.8"], capture_output=True, text=True)
    print(result.stdout)
    print("return code:", result.returncode)

    lines = result.stdout.splitlines()

    latency = None
    loss = None

    for line in lines:
        if "time=" in line:
            after_time = line.split("time=")[1]
            latency_str = after_time.split(" ")[0]
            latency = float(latency_str)

        if "packet loss" in line:
            piece = line.split(",")[-1]
            loss_str = piece.split("%")[0]
            loss = float(loss_str)

    success = result.returncode == 0
    return {"success": success, "latency_ms": latency, "packet_loss_pct": loss}

while True:
    data = ping_once("8.8.8.8")
    print(data)

    conn.execute(
        "INSERT INTO pings (timestamp, latency_ms, packet_loss_pct, success) VALUES (?, ?, ?, ?)",
        (str(datetime.datetime.now()), data["latency_ms"], data["packet_loss_pct"], int(data["success"]))
    )
    conn.commit()

    time.sleep(5)
