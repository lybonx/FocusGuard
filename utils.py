# utils.py
# 작성자: Team Member B
# 기능: 화면에 텍스트 출력 및 졸음 경고(빨간 테두리) 시각화

import cv2

def draw_status(frame, ear_value, is_drowsy):
    """
    화면에 EAR 값과 졸음 상태를 텍스트와 박스로 그려주는 함수
    """
    # 기본 색상: 초록색 (정상)
    color = (0, 255, 0)
    status_text = f"EAR: {ear_value:.2f} - Status: Good"

    # 졸음 상태일 경우: 빨간색 (경고)
    if is_drowsy:
        color = (0, 0, 255)
        status_text = "WAKE UP! DROWSINESS DETECTED!"
        
        # 화면 전체에 빨간 테두리 깜빡임 효과 (두께 20)
        h, w, _ = frame.shape
        cv2.rectangle(frame, (0, 0), (w, h), color, 20)

    # 상단에 상태 텍스트 출력
    cv2.putText(frame, status_text, (10, 30), 
                cv2.FONT_HERSHEY_SIMPLEX, 0.7, color, 2)

    # (선택) 하단에 팀원 이름 크레딧 남기기
    cv2.putText(frame, "FocusGuard by Team AIMHI", (10, frame.shape[0] - 10),
                cv2.FONT_HERSHEY_SIMPLEX, 0.5, (255, 255, 255), 1)