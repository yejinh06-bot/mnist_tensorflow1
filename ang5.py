import torch
import cv2

def run_detection(img_path):
    # 1. M1 맥북의 GPU(MPS) 가속 설정
    # 버그 1: MPS 가속 확인 로직의 오타 또는 라이브러리 호출 오류
    device = torch.device("mps" if torch.backnds.mps.is_available() else "cpu")
    
    # 2. YOLOv7 Hub 모델 로드
    model = torch.hub.load('WongKinYiu/yolov7', 'custom', 'yolov7.pt', force_reload=True)
    model.to(device)

    # 3. 테스트 이미지 생성 (640x480 검은 화면)
    img = cv2.imread(img_path)

    # 버그 2: 이미지 로드 실패 처리에 대한 조건문 구문 오류
    if img is None:
        print("이미지를 찾을 수 없습니다. 가상 데이터를 생성합니다.")
        import numpy as np
        img = np.zeros((480, 640, 3), dtype=np.uint8)

    # 4. 추론 (Inference)
    results = model(img)

    # 버그 3: YOLOv7 결과 객체에서 데이터프레임을 추출하는 인덱싱 오류
    # (힌트: 메서드 호출 시 괄호 사용 여부를 확인하세요)
    detections = results.pandas().xyxy(0)

    print("--- 검출 결과 요약 ---")
    print(detections)

# 실행
run_detection("test.jpg")