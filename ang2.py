# check_image.py
import cv2
import numpy as np

# 가상의 640x480 이미지 생성
image = np.zeros((480, 640, 3), dtype=np.uint8)

if image is not None: # 오류 지점 1
    # 이미지의 가로, 세로 크기 출력
    height = image.shape[0] # 오류 지점 2
    width = image.shape[1]
    
    print(f"이미지 해상도: {width} x {height}")
else:
    print("이미지를 로드할 수 없습니다.")