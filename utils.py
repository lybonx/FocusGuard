# utils.py - 화면 출력 및 유틸리티 (팀원 B 담당)
import cv2

def draw_text(frame, text):
    # 화면 좌표(10, 30)에 빨간색 글씨 출력
    cv2.putText(frame, text, (10, 30), cv2.FONT_HERSHEY_SIMPLEX, 0.7, (0, 0, 255), 2)