# 📸 ESP32-CAM Modern Web Server (KR)

![ESP32-CAM Preview](screenshot1.png)

ESP32-CAM 보드를 위한 모던한 디자인의 웹 서버 프로젝트입니다. 기존의 기본 예제 코드를 한글화하고, UI를 더욱 세련되고 직관적으로 개선하였습니다.

## ✨ 주요 특징
- **모던 UI/UX**: 다크 모드 기반의 세련된 인터페이스와 부드러운 애니메이션 적용
- **한글화**: 모든 설정 항목과 설명이 한글로 되어 있어 초보자도 쉽게 사용 가능
- **상태 정보 대시보드**: 장치 IP, MAC 주소, CPU 주파수, 메모리 상태 등을 실시간 확인
- **최적화된 설정**: 화질, 밝기, 대비 등 카메라 설정을 실시간으로 조절 가능

## 🚀 빠른 시작 가이드

### 1. 환경 준비
- **하드웨어**: ESP32-CAM 보드, USB-to-TTL 모듈
- **소프트웨어**: [Visual Studio Code](https://code.visualstudio.com/) 및 [PlatformIO](https://platformio.org/) 확장 패키지

### 2. 설정
1. `include/secrets.h.example` 파일을 복사하여 `include/secrets.h`을 만듭니다.
2. `include/secrets.h` 파일 안에 본인의 Wi-Fi SSID와 비밀번호를 입력합니다.
   ```cpp
   #define WIFI_SSID     "YOUR_WIFI_SSID"
   #define WIFI_PASSWORD "YOUR_WIFI_PASSWORD"
   ```

### 3. 빌드 및 업로드
1. ESP32-CAM 보드를 PC에 연결합니다. (업로드 모드 체크)
2. PlatformIO에서 **Upload** 버튼을 클릭하여 펌웨어를 업로드합니다.
3. 시리얼 모니터를 통해 할당된 IP 주소를 확인합니다.

## 📁 주요 파일
- `src/CameraWebServer.cpp`: 메인 로직 및 Wi-Fi 연결
- `src/app_httpd.cpp`: 웹 서버 및 카메라 제어 핸들러
- `include/secrets.h`: Wi-Fi 자격 증명 (사용자 생성 필요)
- `index.html`: 모던한 UI 소스 (한글화 적용)
- `CameraWebServer_설정_가이드.md`: 각 설정 항목에 대한 상세 설명서

## 💡 카메라 설정 가이드
상세한 카메라 설정(해상도, 화질, 노출 등) 방법은 [여기](CameraWebServer_설정_가이드.md)를 참고하세요.

## 📄 라이선스
이 프로젝트는 Espressif의 원본 예제 코드를 기반으로 하며, Apache License 2.0을 따릅니다.
