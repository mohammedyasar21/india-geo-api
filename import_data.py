import pandas as pd
import psycopg2

# Step 1: Load only first 100 rows for testing
df = pd.read_excel("India_Master_Data.xlsx")

# Clean column names
df.columns = df.columns.str.strip()

print("Excel loaded successfully")

# Step 2: Connect to NeonDB
conn = psycopg2.connect(
    "postgresql://neondb_owner:npg_bTrKIfS4zlc1@ep-twilight-dawn-ao697pm4-pooler.c-2.ap-southeast-1.aws.neon.tech/neondb?sslmode=require&channel_binding=require"
)
cur = conn.cursor()

# ---------------- STATES ----------------
states = df["STATE NAME"].dropna().unique()

for state in states:
    cur.execute("""
        INSERT INTO states (state_name)
        VALUES (%s)
        ON CONFLICT (state_name) DO NOTHING;
    """, (state,))

conn.commit()
print("States inserted")

# ---------------- DISTRICTS ----------------
for _, row in df.iterrows():
    cur.execute("""
        INSERT INTO districts (district_name, state_id)
        VALUES (
            %s,
            (
                SELECT state_id
                FROM states
                WHERE state_name = %s
                LIMIT 1
            )
        )
        ON CONFLICT DO NOTHING;
    """, (
        row["DISTRICT NAME"],
        row["STATE NAME"]
    ))

conn.commit()
print("Districts inserted")

# ---------------- SUBDISTRICTS ----------------
for _, row in df.iterrows():
    cur.execute("""
        INSERT INTO subdistricts (subdistrict_name, district_id)
        VALUES (
            %s,
            (
                SELECT d.district_id
                FROM districts d
                JOIN states s ON d.state_id = s.state_id
                WHERE d.district_name = %s
                AND s.state_name = %s
                LIMIT 1
            )
        )
        ON CONFLICT DO NOTHING;
    """, (
        row["SUB-DISTRICT NAME"],
        row["DISTRICT NAME"],
        row["STATE NAME"]
    ))

conn.commit()
print("Subdistricts inserted")

# ---------------- VILLAGES ----------------
for _, row in df.iterrows():
    cur.execute("""
        INSERT INTO villages (village_name, subdistrict_id)
        VALUES (
            %s,
            (
                SELECT sd.subdistrict_id
                FROM subdistricts sd
                JOIN districts d ON sd.district_id = d.district_id
                JOIN states s ON d.state_id = s.state_id
                WHERE sd.subdistrict_name = %s
                AND d.district_name = %s
                AND s.state_name = %s
                LIMIT 1
            )
        )
        ON CONFLICT DO NOTHING;
    """, (
        row["Area Name"],
        row["SUB-DISTRICT NAME"],
        row["DISTRICT NAME"],
        row["STATE NAME"]
    ))

conn.commit()
print("Villages inserted")

# Close connection
cur.close()
conn.close()

print("DATA IMPORT COMPLETED SUCCESSFULLY!")