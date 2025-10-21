#!/usr/bin/env python
# -*- coding: utf-8 -*-

import cv2
import mediapipe as mp

# =========================================
# 🧩 Mediapipe 초기화
# =========================================
mp_face = mp.solutions.face_mesh        # 얼굴 메쉬 모듈
mp_drawing = mp.solutions.drawing_utils
mp_styles = mp.solutions.drawing_styles

# 얼굴 감지 모델 초기화
face_mesh = mp_face.FaceMesh(
    static_image_mode=False,        # 동영상 입력 모드
    max_num_faces=2,                # 최대 얼굴 개수
    refine_landmarks=True,          # 눈, 입, 홍채 등 세밀한 특징 감지
    min_detection_confidence=0.5,   # 탐지 신뢰도
    min_tracking_confidence=0.5     # 추적 신뢰도
)

# =========================================
# 📸 카메라 연결
# =========================================
# cap = cv2.VideoCapture(0)            # 웹캠 사용 시
cap = cv2.VideoCapture("face.mp4")     # 동영상 파일 사용 시

print("📷 얼굴 감지 시작 — ESC를 눌러 종료합니다.")

while cap.isOpened():
    success, image = cap.read()
    if not success:
        print("⚠️ 프레임을 읽지 못했습니다. 카메라 연결을 확인하세요.")
        break

    # 좌우 반전 (셀카 모드)
    image = cv2.flip(image, 1)

    # BGR → RGB 변환
    image_rgb = cv2.cvtColor(image, cv2.COLOR_BGR2RGB)

    # 얼굴 인식 수행
    result = face_mesh.process(image_rgb)

    # 🎯 얼굴 랜드마크 표시
    if result.multi_face_landmarks:
        for face_landmarks in result.multi_face_landmarks:
            mp_drawing.draw_landmarks(
                image,
                face_landmarks,
                mp_face.FACEMESH_TESSELATION,
                mp_styles.get_default_face_mesh_tesselation_style(),
                mp_styles.get_default_face_mesh_contours_style()
            )
            mp_drawing.draw_landmarks(
                image,
                face_landmarks,
                mp_face.FACEMESH_IRISES,
                mp_styles.get_default_face_mesh_iris_connections_style()
            )

    # 화면 표시
    cv2.imshow('😊 MediaPipe Face Detector', image)

    # ESC 키로 종료
    if cv2.waitKey(5) & 0xFF == 27:
        print("👋 종료합니다.")
        break

# =========================================
# 🔚 종료 처리
# =========================================
cap.release()
cv2.destroyAllWindows()
