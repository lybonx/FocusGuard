# detectors.py
# 작성자: Team Member A
# 기능: 눈의 종횡비(EAR) 계산 및 졸음 판단 로직

import numpy as np
from scipy.spatial import distance as dist

def calculate_ear(eye):
    """
    눈의 랜드마크 좌표(6개)를 받아 눈의 종횡비(EAR)를 계산합니다.
    eye: [(x, y), ...] 형태의 좌표 리스트
    """
    if len(eye) < 6:
        return 0.0

    # 눈의 세로 길이 (p2-p6, p3-p5) 계산
    A = dist.euclidean(eye[1], eye[5])
    B = dist.euclidean(eye[2], eye[4])

    # 눈의 가로 길이 (p1-p4) 계산
    C = dist.euclidean(eye[0], eye[3])

    # EAR 계산 공식
    ear = (A + B) / (2.0 * C)
    return ear

def check_drowsiness(ear, threshold=0.25):
    """
    EAR 값이 특정 임계값(threshold)보다 낮으면 졸음으로 판단합니다.
    일반적으로 눈을 감으면 EAR 값이 0.2 밑으로 떨어집니다.
    """
    if ear < threshold:
        return True # 졸음 상태
    else:
        return False # 정상 상태