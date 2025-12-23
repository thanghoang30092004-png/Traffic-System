import string
import easyocr
# khởi tạo ocr
reader = easyocr.Reader(['en'], gpu=False)

dict_char_to_int = {'O': '0',
                    'I': '1',
                    'J': '3',
                    'A': '4',
                    'G': '6',
                    'S': '5'}
dict_int_to_char = {'0': 'O',
                    '1': 'I',
                    '3': 'J',
                    '4': 'A',
                    '6': 'G',
                    '5': 'S'}
def license_complies_format(text):
    '''
        kiểm tra xem biển số xe có tuân thủ định  dạng bắt buộc hay không
        Input:
            text(str): Văn bản biển số xe
        Output:
            bool :True nếu biển số xe tuân thủ định dạng,False nếu không
    '''
    if len(text) != 7:
        return False

    if (text[0] in string.ascii_uppercase or text[0] in dict_int_to_char.keys()) and \
            (text[1] in string.ascii_uppercase or text[1] in dict_int_to_char.keys()) and \
            (text[2] in ['0', '1', '2', '3', '4', '5', '6', '7', '8', '9'] or text[
                2] in dict_char_to_int.keys()) and \
            (text[3] in ['0', '1', '2', '3', '4', '5', '6', '7', '8', '9'] or text[
                3] in dict_char_to_int.keys()) and \
            (text[4] in string.ascii_uppercase or text[4] in dict_int_to_char.keys()) and \
            (text[5] in string.ascii_uppercase or text[5] in dict_int_to_char.keys()) and \
            (text[6] in string.ascii_uppercase or text[6] in dict_int_to_char.keys()):
        return True

    else:
        return False

def format_license(text):
    '''
    Định dạng văn bản biển số xe bằng cách chuyển đồi các ký tự sử dụng
    từ điển ánh xạ
    Input:
        Text(chuỗi): Văn bản biển số xe
    Trả về:
        str: Văn bản biển số xe đã định dạng
    '''
    license_plate_ = ""
    mapping = {0: dict_int_to_char, 1: dict_int_to_char, 4: dict_int_to_char, 5: dict_int_to_char, 6: dict_int_to_char,
               2: dict_char_to_int, 3: dict_char_to_int
    }
    for j in range(7):
        if text[j] in mapping[j].keys():
            license_plate_ += mapping[j][text[j]]
        else:
            license_plate_ += text[j]
    return license_plate_
def read_license_plate(license_plate_crop):
    '''
    Định dạng văn bản biến sô xe bằng cách chuyển đổi các ký tự sử dụng từ điển ánh xạ
    Input:
        Text(văn bản biển số xe)
    Output:
        String : Văn bản biển số xe đã được định dạng
    '''
    detections = reader.readtext(license_plate_crop)
    for detection in detections:
        bbox, text, score = detection
        text = text.upper().replace(' ', '')
        if license_complies_format(text):
            return format_license(text), score

    return None, None
def get_car(license_plate, track_ids):
    '''
    Tim ID và boudingbox của xe chứa biển số
    Input:
        license_plate(tuple): (x1,y1,x2,y2,score,class_id)
        track_ids(list): danh sách các track(object Track)
    Output:
        tuple:(x1,y1,x2,y2,car_id)
        hoặc (-1,-1,-1,-1,-1) nếu không tìm thấy
    '''
    lpx1, lpy1, lpx2, lpy2, score, class_id = license_plate
    foundIt = False
    for track in track_ids:
        if not track.is_confirmed() or track.time_since_update > 1:
            continue

        x1, y1, x2, y2 = track.to_ltrb()# bbox của xe
        car_id = track.track_id
        #check biển số nằm trong xe
        if lpx1 > x1 and lpy1 > y1 and lpx2 < x2 and lpy2 < y2:
            return x1, y1, x2, y2, car_id

    return -1, -1, -1, -1, -1

