import sqlite3

# Connect to the correct database
conn = sqlite3.connect('himalayan_database.db')
cur = conn.cursor()

try:
    # Run the query to check image filenames
    cur.execute("SELECT membid, fname, lname, image FROM members WHERE fname = 'Dawa'")
    rows = cur.fetchall()

    if rows:
        for row in rows:
            membid, fname, lname, image = row
            print(f"Member ID: {membid}, Name: {fname} {lname}, Image: {image}")
    else:
        print("No members named 'Dawa' found.")

except sqlite3.OperationalError as e:
    print(f"Database error: {e}")

finally:
    conn.close()


