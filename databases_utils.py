import sqlite3

DB_PATH = 'list_license_plate.db'

def update_best_plate(car_id, plate_text, score, frame_nmr):
    #nếu OCR không đọc được bỏ qua
    if plate_text is None or score is None:
        return
    conn = sqlite3.connect(DB_PATH)
    curr = conn.cursor()
    # check xem xe đã tồn tại chưa
    curr.execute('SELECT score FROM best_plates WHERE car_id = ?', (car_id,))
    results = curr.fetchone()
    # nếu chưa có thì thêm mới
    if results is None:
        curr.execute('''
            INSERT INTO best_plates (car_id, plate, score, frame)
            VALUES (?, ?, ?, ?)
            ''', (car_id, plate_text, score, frame_nmr))
        conn.commit()
        conn.close()
        return

    old_score = results[0]
    # đã có -> score mới cao hơn mới cập nhật
    if old_score is None or score > old_score:
        curr.execute('''
            UPDATE best_plates
            SET plate = ?, score = ?, frame = ?
            WHERE car_id = ?
            ''', (plate_text, score, frame_nmr, car_id))

        conn.commit()
        conn.close()



