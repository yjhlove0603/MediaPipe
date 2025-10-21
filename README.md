
## 📚 개요

이 프로젝트는 **인공지능(AI)**의 기본 개념과 **MediaPipe**를 이용한 실습을 중심으로 구성되었습니다.  
Python 환경에서 손/얼굴 인식, 이미지 분할 등 다양한 **AI 비전 기능**을 직접 테스트하며 학습합니다.

---

## 🧩 인공지능의 기본 개념

| 구분 | 설명 |
|------|------|
| **규칙 기반 (Rule-based)** | 사람이 직접 규칙을 설계하여 알고리즘을 구성 (`y=f(x)`) |
| **학습 기반 (Learning-based)** | 데이터(x)와 정답(y)로부터 모델을 학습하여 규칙을 자동 추론 |
| **최적화 (Optimization)** | 손실함수 L(f(x), y)을 최소화하는 파라미터를 찾는 과정 |
| **일반화 (Generalization)** | 학습에 사용되지 않은 새로운 입력에서도 올바른 결과를 도출 |

### AI, ML, DL 관계
- **AI:** 지능적 행동을 하는 모든 기계  
- **ML:** 데이터에서 스스로 학습하는 기계  
- **DL:** 인간의 뇌 구조(신경망)를 모방하여 학습하는 기계  

---

## 🛠️ 인공지능 개발 과정

1. **데이터 수집:** 센서, 로그, 웹, 이미지 등 다양한 출처  
2. **데이터 정제:** 결측치·이상치 제거, 중복 제거  
3. **데이터 가공:** 정규화, 스케일링, 특징(feature) 추출  
4. **라벨링:** 지도학습용 정답(label) 부여  
5. **모델 선택:** 분류·회귀·군집 등에 맞는 알고리즘(CNN, SVM, RF 등) 선택  
6. **학습 (Training):** 데이터로부터 규칙 학습  
7. **추론 (Inference):** 새로운 데이터에 대한 예측 및 성능 평가  

---

## 🤖 MediaPipe 소개

Google AI 팀에서 개발한 **멀티모달 인지 파이프라인 프레임워크**  
- CVPR 2019 공개 / C++ 기반 경량 모델  
- **CPU만으로도 실시간 (20~30FPS)** 처리 가능  
- Android, iOS, Web, Python 등 다양한 플랫폼 지원  
- 얼굴, 손, 포즈 등 사람 관련 인식에 특화  

공식 문서: [https://ai.google.dev/edge/mediapipe/](https://ai.google.dev/edge/mediapipe/)

---

## 🧠 주요 기능

### 🎨 Vision
- **Image Classification** : 이미지 카테고리 분류  
- **Object Detection** : 객체 위치 및 클래스 탐지  
- **Image Segmentation** : 배경/인물 분리  
- **Hand & Face Detection** : 손, 얼굴 키포인트 인식  

### ✍️ Text
- **Text Classification** : 감정 분석, 스팸 필터  
- **Text Embedding** : 의미 기반 검색, 추천 시스템  
- **Language Detection** : 다국어 입력 자동 전환  

### 🎧 Audio
- **Audio Classification** : 박수, 음악, 새소리 등 소리 종류 분류  

### 🌈 Generative (생성형)
- **LLM Inference** : 온디바이스 대형언어모델 추론 (요약/QA)  
- **RAG (검색 증강 생성)** : 지식 검색 기반 응답 생성  
- **Function Calling** : 일정 조회, IoT 제어  
- **Image Generation** : 이미지 생성 및 프롬프트 기반 편집  

---

## ⚙️ 개발 환경 설정 (VS Code)

1. **프로젝트 생성**
   ```bash
   mkdir MediaPipe
   cd MediaPipe
