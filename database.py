import sqlite3

def init_db():
    conn = sqlite3.connect('list_license_plate.db')
    cur = conn.cursor()
    cur.execute('''
    CREATE TABLE IF NOT EXISTS best_plates(
            car_id INTEGER PRIMARY KEY,
            plate TEXT,
            score REAL,
            frame INTEGER
            ) 
                ''')

    conn.commit()
    conn.close()

if __name__ == '__main__':
    init_db()
    