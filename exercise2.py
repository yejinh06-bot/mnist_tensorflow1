import cv2

# 1. Haar Cascade 얼굴 인식 모델 로드
# OpenCV 설치 시 기본적으로 제공되는 정면 얼굴 인식용 XML 파일 경로를 지정합니다.
face_cascade = cv2.CascadeClassifier(cv2.data.haarcascades + 'haarcascade_frontalface_default.xml')

# 2. 웹캠 캡처 객체 생성 (0번은 기본 카메라를 의미합니다)
cap = cv2.VideoCapture(0)

if not cap.isOpened():
    print("카메라를 열 수 없습니다.")
    exit()

print("얼굴 검출을 시작합니다. 종료하려면 'q' 키를 누르세요.")

while True:
    # 3. 카메라에서 프레임 읽어오기
    ret, frame = cap.read()
    if not ret:
        print("프레임을 읽어올 수 없습니다.")
        break

    # 4. 흑백 이미지로 변환 (얼굴 인식은 형태의 명암을 사용하므로 흑백 영상 처리가 훨씬 빠릅니다)
    gray = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)

    # 5. 얼굴 검출 수행
    faces = face_cascade.detectMultiScale(
        gray,
        scaleFactor=1.1,   # 이미지 피라미드 스케일 (작을수록 꼼꼼히 찾지만 느려짐)
        minNeighbors=5,    # 최소 이웃 사각형 수 (높을수록 덜 찾아내지만 정확도가 올라감)
        minSize=(30, 30)   # 검출할 얼굴의 최소 크기
    )

    # 6. 검출된 얼굴 영역에 사각형 그리기
    for (x, y, w, h) in faces:
        # cv2.rectangle(이미지, 좌상단 좌표, 우하단 좌표, 색상(B,G,R), 선 두께)
        cv2.rectangle(frame, (x, y), (x+w, y+h), (255, 0, 0), 2)

    # 7. 화면에 결과 출력
    cv2.imshow('Face Detection (Press q to exit)', frame)

    # 8. 'q' 키를 누르면 무한 루프 종료
    if cv2.waitKey(1) & 0xFF == ord('q'):
        break

# 9. 사용한 자원 해제 및 창 닫기
cap.release()
cv2.destroyAllWindows()