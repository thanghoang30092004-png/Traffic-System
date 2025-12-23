
import os
import numpy as np
import random
import cv2
from ultralytics import YOLO
from deep_sort_realtime.deepsort_tracker import DeepSort
from add_funtion import get_car, read_license_plate
from databases_utils import update_best_plate

video_path=r'D:\test\KHOA_LUAN_TOT_NGHiEP\sample.mp4'
tracker = DeepSort(max_age=40)
results = {}
#load models
coco_models = YOLO('yolov8n.pt')
license_plate_detector = YOLO('license_plate_detector (1).pt')# model nhận diện vị trí biển số xe


vehicles = [2, 3, 5, 7]
#loadvideo

cap = cv2.VideoCapture(video_path)
frame_nmr = -1
ret = True
while ret:
    frame_nmr += 1
    ret, frame = cap.read()
    if ret:
        results[frame_nmr] = {}
        # detect vehicles
        detections = coco_models(frame)[0]
        detections_ = []
        for detection in detections.boxes.data.tolist():
            x1, y1, x2, y2, score, class_id = detection
            x1 = int(x1)
            y1 = int(y1)
            x2 = int(x2)
            y2 = int(y2)
            w = x2 - x1
            h = y2 - y1
            class_id = int(class_id)
            if int(class_id) in vehicles:
                detections_.append([[x1, y1, w, h], score, class_id])
                #print(detections_)

        #tracker vehicles
        track_ids = tracker.update_tracks(detections_, frame=frame)
        #phát hiện biển số xe
        license_plates = license_plate_detector(frame)[0]
        for license_plate in license_plates.boxes.data.tolist():
            x1, y1, x2, y2, score, class_id = license_plate
            #tìm tọa độ xe chứa biển số
            xcar1, ycar1, xcar2, ycar2, car_id = get_car(license_plate, track_ids)#viết hàm

            #check xe
            if car_id != -1:
                #cắt biển số xe
                license_plate_crop = frame[int(y1):int(y2), int(x1):int(x2), :]
                #xử lý biển số xe
                license_plate_crop_gray = cv2.cvtColor(license_plate_crop, cv2.COLOR_BGR2GRAY)
                _, license_plate_crop_thresh = cv2.threshold(license_plate_crop_gray, 64, 255, cv2.THRESH_BINARY_INV)
                # đọc biển số xe
                license_plate_text, license_plate_text_score = read_license_plate(license_plate_crop_thresh)#viết hàm
                # cập nhật vào cơ sở dữ liệu
                update_best_plate(car_id, license_plate_text, license_plate_text_score, frame_nmr)














