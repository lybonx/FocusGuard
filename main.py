# main.py - 전체 프로그램 실행 파일
import cv2
import detectors  # 우리가 만들 모듈
import utils      # 우리가 만들 모듈

# 웹캠 실행 (0번은 기본 카메라)
cap = cv2.VideoCapture(0)

while cap.isOpened():
    ret, frame = cap.read()
    if not ret:
        break
    
    # 나중에 여기에 팀원들이 만든 기능을 추가할 예정
    utils.draw_text(frame, "FocusGuard Initialized")
    
    cv2.imshow('FocusGuard', frame)
    
    # 'q' 키를 누르면 종료
    if cv2.waitKey(1) & 0xFF == ord('q'):
        break

cap.release()
cv2.destroyAllWindows()