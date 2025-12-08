# main.py
# 작성자: Team Leader (사용자)
# 기능: 웹캠 실행, 얼굴 인식, 팀원 모듈(detectors, utils) 통합

import cv2
import time
import numpy as np
import detectors  # 팀원 A가 만든 것
import utils      # 팀원 B가 만든 것

def main():
    # 1. 웹캠 설정
    cap = cv2.VideoCapture(1)
    
    # 얼굴 인식용 모델 (OpenCV 내장) 로드
    # 현재 폴더에 있는 파일을 직접 읽습니다
    face_cascade = cv2.CascadeClassifier('haarcascade_frontalface_default.xml')

    print("FocusGuard 시작! (종료: 'q', 졸음 테스트: 's' 키 누르고 있기)")

    while cap.isOpened():
        ret, frame = cap.read()
        if not ret:
            print("카메라를 찾을 수 없습니다.")
            break

        # 거울 모드 (좌우 반전)
        frame = cv2.flip(frame, 1)
        gray = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)

        # ---------------------------------------------------------
        # [기본 기능] 얼굴 인식 (OpenCV 내장 기능 활용)
        # ---------------------------------------------------------
        faces = face_cascade.detectMultiScale(gray, 1.1, 4)
        for (x, y, w, h) in faces:
            # 얼굴에 파란 박스 그리기
            cv2.rectangle(frame, (x, y), (x+w, y+h), (255, 0, 0), 2)

        # ---------------------------------------------------------
        # [팀원 A & B 모듈 통합 테스트]
        # ---------------------------------------------------------
        # 현재 mediapipe 문제로 눈 좌표가 없으므로, 
        # 's' 키를 누르면 졸음 상태라고 가정하고 시뮬레이션합니다.
        
        key = cv2.waitKey(1) & 0xFF
        
        # 가짜 데이터 생성 (테스트용)
        # 's' 키를 누르면 EAR 값을 0.15(졸음)로, 아니면 0.3(정상)으로 설정
        if key == ord('s'):
            current_ear = 0.15 
        else:
            current_ear = 0.30

        # 팀원 A의 모듈 사용 (졸음 판단)
        is_drowsy = detectors.check_drowsiness(current_ear)

        # 팀원 B의 모듈 사용 (화면 그리기)
        utils.draw_status(frame, current_ear, is_drowsy)

        # ---------------------------------------------------------
        # [팀장] 화면 출력
        # ---------------------------------------------------------
        cv2.imshow('FocusGuard', frame)

        # 'q' 키로 종료
        if key == ord('q'):
            break

    cap.release()
    cv2.destroyAllWindows()

if __name__ == "__main__":
    main()