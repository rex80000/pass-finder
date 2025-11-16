# Python 설치 없이 실행 파일(.exe) 만드는 방법

Windows에 Python을 설치하지 않고도 .exe 파일을 만들 수 있습니다.

## 방법 1: Python Portable 사용 (권장)

### 1단계: Python Portable 다운로드

1. https://www.python.org/downloads/windows/ 접속
2. "Windows embeddable package (64-bit)" 다운로드
   - 또는 직접 링크: https://www.python.org/ftp/python/3.11.9/python-3.11.9-embed-amd64.zip
3. 다운로드한 zip 파일을 프로젝트 폴더에 압축 해제
   - 예: `C:\pass-finder\python-embed\`

### 2단계: pip 설치

1. https://bootstrap.pypa.io/get-pip.py 다운로드
2. 명령 프롬프트를 열고 프로젝트 폴더로 이동:
   ```cmd
   cd C:\pass-finder
   ```
3. pip 설치:
   ```cmd
   python-embed\python.exe get-pip.py
   ```

### 3단계: 실행 파일 생성

프로젝트 폴더에서 `build_portable.bat` 파일을 더블 클릭하거나 명령 프롬프트에서 실행:

```cmd
build_portable.bat
```

### 4단계: 정리

`dist\DocumentSearcher.exe` 파일이 생성되면:
- 이 파일만 있으면 다른 컴퓨터에서도 실행 가능
- `python-embed` 폴더는 삭제 가능
- Python이 설치되어 있지 않은 컴퓨터에서도 실행 가능

---

## 방법 2: 온라인 빌드 서비스 사용

GitHub Actions를 사용하여 자동으로 빌드할 수 있습니다.

### GitHub Actions 설정

`.github/workflows/build.yml` 파일을 사용하여 자동 빌드:

1. GitHub에 프로젝트 업로드
2. Actions 탭에서 workflow 실행
3. 완료되면 Artifacts에서 .exe 다운로드

---

## 방법 3: 친구/동료 컴퓨터 이용

Python이 설치된 다른 Windows 컴퓨터에서:

```cmd
cd C:\path\to\pass-finder
build_exe.bat
```

실행 후 `dist\DocumentSearcher.exe` 파일만 복사하여 사용

---

## 생성된 실행 파일 사용법

`DocumentSearcher.exe` 파일을:
- 더블 클릭하여 바로 실행
- 다른 컴퓨터에 복사하여 사용
- Python 설치 불필요
- 모든 필요한 라이브러리가 포함되어 있음

## 주의사항

- 처음 실행 시 Windows Defender에서 경고가 나올 수 있습니다
  - "추가 정보" → "실행" 클릭
- 이는 정상적인 현상입니다 (서명되지 않은 실행 파일)
- 백신 프로그램이 차단할 수 있으니 예외 처리 필요할 수 있음

## 파일 크기

- 생성된 .exe 파일은 약 20-30MB입니다
- 모든 라이브러리가 포함된 단일 실행 파일입니다
