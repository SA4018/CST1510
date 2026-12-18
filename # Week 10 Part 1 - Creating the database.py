# Week 10 Part 1 - Creating the database table
# I kept forgetting to use IF NOT EXISTS at first!
import sqlite3

# connect to the database
with sqlite3.connect("ops.db") as conn:
    cursor = conn.cursor()

    # create the devices table
    cursor.execute(
        "CREATE TABLE IF NOT EXISTS devices ("
        "id INTEGER PRIMARY KEY, "
        "name TEXT NOT NULL, "
        "ip TEXT NOT NULL, "
        "active INTEGER NOT NULL)"
    )

print("Table created successfully!")
# Week 10 Part 2 - Adding and reading data
import sqlite3

with sqlite3.connect("ops.db") as conn:
    cursor = conn.cursor()

    # insert a new device (using ? placeholders - very important!)
    cursor.execute(
        "INSERT INTO devices (name, ip, active) VALUES (?, ?, ?)",
        ("AP-Lobby", "10.0.0.10", 1)
    )

    # get all active devices
    cursor.execute(
        "SELECT name, ip FROM devices WHERE active = ?",
        (1,)
    )

    all_devices = cursor.fetchall()

print("Active devices:")
for device in all_devices:
    print(device)
    # Week 10 Part 3 - Updating and deleting records
import sqlite3

with sqlite3.connect("ops.db") as conn:
    cursor = conn.cursor()

    # update a device to inactive
    cursor.execute(
        "UPDATE devices SET active = ? WHERE name = ?",
        (0, "AP-Lobby")
    )

    # delete an old device
    cursor.execute(
        "DELETE FROM devices WHERE name = ?",
        ("Old-Switch",)
    )

    # show everything now
    cursor.execute("SELECT * FROM devices")
    result = cursor.fetchall()

print("All devices after changes:")
for row in result:
    print(row)