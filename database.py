import sqlite3

def connect():
    return sqlite3.connect("finance.db")

def create_table():
    conn = connect()
    cursor = conn.cursor()
    cursor.execute("""
    CREATE TABLE IF NOT EXISTS zaznamy (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        typ TEXT,
        suma REAL,
        kategoria TEXT,
        datum TEXT,
        poznamka TEXT
    )
    """)
    conn.commit()
    conn.close()

def add_record(typ, suma, kategoria, datum, poznamka):
    conn = connect()
    cursor = conn.cursor()
    cursor.execute("""
        INSERT INTO zaznamy (typ, suma, kategoria, datum, poznamka)
        VALUES (?, ?, ?, ?, ?)
    """, (typ, suma, kategoria, datum, poznamka))
    conn.commit()
    conn.close()

def get_all_records():
    conn = connect()
    cursor = conn.cursor()
    cursor.execute("SELECT * FROM zaznamy ORDER BY datum DESC")
    rows = cursor.fetchall()
    conn.close()
    return rows

def delete_record(record_id):
    conn = connect()
    cursor = conn.cursor()
    cursor.execute("DELETE FROM zaznamy WHERE id = ?", (record_id,))
    conn.commit()
    conn.close()

def update_record(record_id, typ, suma, kategoria, datum, poznamka):
    conn = connect()
    cursor = conn.cursor()
    cursor.execute("""
        UPDATE zaznamy
        SET typ = ?, suma = ?, kategoria = ?, datum = ?, poznamka = ?
        WHERE id = ?
    """, (typ, suma, kategoria, datum, poznamka, record_id))
    conn.commit()
    conn.close()

def get_filtered_records(typ=None, kategoria=None, mesiac=None, rok = None):
    conn = connect()
    cursor = conn.cursor()
    

    query = "SELECT * FROM zaznamy WHERE 1=1"
    params = []

    if typ and typ != "všetko":
        query += " AND typ = ?"
        params.append(typ)

    if kategoria and kategoria != "všetko":
        query += " AND kategoria LIKE ?"
        params.append(f"%{kategoria}%")

    if mesiac and mesiac != "všetko":
        query += " AND strftime('%Y-%m', datum) = ?"
        params.append(f"{rok}-{mesiac}")
    else:
        query += " AND strftime('%Y', datum) = ?"
        params.append(f"{rok}")
    query += " ORDER BY datum DESC"
    
    
    
    cursor.execute(query, params)
    rows = cursor.fetchall()
    conn.close()
    return rows

def get_statistics(rok, mesiac):
    conn = connect()
    cursor = conn.cursor()
    if mesiac != "všetko":
        ym = f"{rok}-{mesiac}"

        cursor.execute("""
            SELECT typ, SUM(suma)
            FROM zaznamy
            WHERE strftime('%Y-%m', datum) = ?           
            GROUP BY typ
        """, (ym,))
    else:
        ym = f"{rok}"

        cursor.execute("""
            SELECT typ, SUM(suma)
            FROM zaznamy
            WHERE strftime('%Y', datum) = ?           
            GROUP BY typ
        """, (ym,))
    

    data = cursor.fetchall()
    conn.close()

    stats = {"príjem": 0, "výdavok": 0, "rozdiel": 0}
    for typ, suma in data:
        stats[typ] = suma
    stats["rozdiel"] = stats["príjem"] - stats["výdavok"]
    return stats

def get_expenses_by_category(rok, mesiac):
    conn = connect()
    cursor = conn.cursor()

    if mesiac != "všetko":
        ym = f"{rok}-{mesiac}"

        cursor.execute("""
            SELECT kategoria, SUM(suma)
            FROM zaznamy
            WHERE typ = 'výdavok' AND strftime('%Y-%m', datum) = ?
            GROUP BY kategoria
        """, (ym,))
    else:
        ym = f"{rok}"

        cursor.execute("""
            SELECT kategoria, SUM(suma)
            FROM zaznamy
            WHERE typ = 'výdavok' AND strftime('%Y', datum) = ?
            GROUP BY kategoria
        """, (ym,))

    data = cursor.fetchall()
    conn.close()

    return dict(data)

