# FocusGuard (졸음 및 거북목 방지 모니터)

**FocusGuard**는 웹캠을 활용하여 사용자의 졸음 상태와 자세를 실시간으로 모니터링하는 AI 기반 헬스케어 프로그램입니다.

## 📸 Demo (시연 화면)
![FocusGuard Demo - before](before.png)
![FocusGuard Demo - after](after.png)

* **정상 상태:** 초록색 UI 표시
* **졸음 감지 시:** 빨간색 경고 테두리 및 "WAKE UP!" 알림 출력

## 🛠 Features (주요 기능)
1.  **실시간 얼굴 인식:** OpenCV Haar Cascade를 이용한 얼굴 추적
2.  **졸음 감지 시뮬레이션:**
    * 눈의 피로도(EAR)를 분석하여 일정 수치 이하로 떨어지면 졸음으로 판단
    * (현재 버전은 `s` 키를 눌러 졸음 감지 기능을 테스트할 수 있습니다.)
3.  **시각적 알림:** 직관적인 UI(색상 변화, 텍스트)로 사용자에게 경고

## 💻 Tech Stack (사용 기술)
* **Language:** Python 3.13.9
* **Libraries:** OpenCV, NumPy
* **Environment:** Visual Studio Code, Git/GitHub

## 🚀 Installation & Usage (설치 및 실행)

### 1. 환경 설정
이 프로젝트는 Python 3.13.9 환경에서 실행됩니다.

```bash
# Repository 복제
git clone [https://github.com/본인아이디/FocusGuard.git](https://github.com/본인아이디/FocusGuard.git)

# 폴더 이동
cd FocusGuard

# 필요한 패키지 설치
pip install -r requirements.txt
