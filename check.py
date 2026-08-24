import sqlite3

conn = sqlite3.connect('wifi.db')
rows = conn.execute("SELECT * FROM pings").fetchall()

for row in rows:
    print(row)

total = conn.execute("SELECT COUNT(*) FROM pings").fetchone()[0]
print("total pings:", total)

failed = conn.execute("SELECT COUNT(*) FROM pings WHERE success = 0").fetchone()[0]
print("failed pings:", failed)

avg_latency = conn.execute("SELECT AVG(latency_ms) FROM pings").fetchone()[0]
print("average latency:", avg_latency)

if failed == 0:
    print("Wi-Fi behaved itself, Suspicious. Don't get used it.")
else:
    print(f"Wi-Fi dropped {failed} times. It knew you had things to do.")

if avg_latency > 100:
    print(f"Average latency is {avg_latency:.0f}ms. That's not internet, that's a suggestion.")
else:
    print(f"Average latency {avg_latency:.0f}ms. Fine. I'll allow it.")