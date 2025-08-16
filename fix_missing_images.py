import sqlite3

# Connect to your database
conn = sqlite3.connect('himalayan_database.db')
cur = conn.cursor()

# Find members where image is NULL or empty
cur.execute("SELECT membid, fname, lname FROM members WHERE image IS NULL OR TRIM(image) = ''")
missing = cur.fetchall()

print(f"Found {len(missing)} member(s) missing profile images:")
for row in missing:
    print(f" - {row[1]} {row[2]} (ID: {row[0]})")

# Update them to use 'default.jpg'
cur.execute("UPDATE members SET image = 'default.jpg' WHERE image IS NULL OR TRIM(image) = ''")
conn.commit()

print("✅ All missing images have been set to 'default.jpg'.")

conn.close()
