from fastapi import FastAPI
import psycopg2

app = FastAPI()

# Home route
@app.get("/")
def home():
    return {"message": "India Geo API is running"}


# Get all states
@app.get("/states")
def get_states():
    conn = psycopg2.connect(
        "postgresql://neondb_owner:npg_bTrKIfS4zlc1@ep-twilight-dawn-ao697pm4-pooler.c-2.ap-southeast-1.aws.neon.tech/neondb?sslmode=require&channel_binding=require"
    )
    cur = conn.cursor()

    cur.execute("SELECT * FROM states;")
    data = cur.fetchall()

    cur.close()
    conn.close()

    return {"states": data}


# Get districts by state_id
@app.get("/districts/{state_id}")
def get_districts(state_id: int):
    conn = psycopg2.connect(
        "postgresql://neondb_owner:npg_bTrKIfS4zlc1@ep-twilight-dawn-ao697pm4-pooler.c-2.ap-southeast-1.aws.neon.tech/neondb?sslmode=require&channel_binding=require"
    )
    cur = conn.cursor()

    cur.execute("SELECT * FROM districts WHERE state_id = %s;", (state_id,))
    data = cur.fetchall()

    cur.close()
    conn.close()

    return {"districts": data}


# Get subdistricts by district_id
@app.get("/subdistricts/{district_id}")
def get_subdistricts(district_id: int):
    conn = psycopg2.connect(
        "postgresql://neondb_owner:npg_bTrKIfS4zlc1@ep-twilight-dawn-ao697pm4-pooler.c-2.ap-southeast-1.aws.neon.tech/neondb?sslmode=require&channel_binding=require"
    )
    cur = conn.cursor()

    cur.execute("SELECT * FROM subdistricts WHERE district_id = %s;", (district_id,))
    data = cur.fetchall()

    cur.close()
    conn.close()

    return {"subdistricts": data}


# Get villages by subdistrict_id
@app.get("/villages/{subdistrict_id}")
def get_villages(subdistrict_id: int):
    conn = psycopg2.connect(
        "postgresql://neondb_owner:npg_bTrKIfS4zlc1@ep-twilight-dawn-ao697pm4-pooler.c-2.ap-southeast-1.aws.neon.tech/neondb?sslmode=require&channel_binding=require"
    )
    cur = conn.cursor()

    cur.execute("SELECT * FROM villages WHERE subdistrict_id = %s;", (subdistrict_id,))
    data = cur.fetchall()

    cur.close()
    conn.close()

    return {"villages": data}


# Search villages
@app.get("/search")
def search(q: str):
    conn = psycopg2.connect(
        "postgresql://neondb_owner:npg_bTrKIfS4zlc1@ep-twilight-dawn-ao697pm4-pooler.c-2.ap-southeast-1.aws.neon.tech/neondb?sslmode=require&channel_binding=require"
    )
    cur = conn.cursor()

    cur.execute("""
        SELECT village_name
        FROM villages
        WHERE village_name ILIKE %s
        LIMIT 10;
    """, ('%' + q + '%',))

    data = cur.fetchall()

    cur.close()
    conn.close()

    return {"results": data}