# 가장 빠른 실행 파일(.exe) 만들기

Python 설치 없이 Windows 실행 파일을 만드는 3가지 방법을 안내합니다.

---

## 방법 1: GitHub Actions 사용 (가장 쉬움) ⭐

**장점**: 아무것도 설치할 필요 없음, 자동으로 빌드됨

### 단계

1. **GitHub 계정 만들기** (없다면)
   - https://github.com 접속
   - Sign up 클릭

2. **새 Repository 만들기**
   - https://github.com/new 접속
   - Repository name: `pass-finder` (또는 원하는 이름)
   - Public 또는 Private 선택
   - "Create repository" 클릭

3. **프로젝트 업로드**

   명령 프롬프트에서 프로젝트 폴더로 이동:
   ```cmd
   cd C:\pass-finder
   git init
   git add .
   git commit -m "Initial commit"
   git remote add origin https://github.com/사용자명/pass-finder.git
   git push -u origin main
   ```

   또는 GitHub Desktop 사용:
   - https://desktop.github.com/ 에서 GitHub Desktop 다운로드
   - 프로젝트 폴더를 드래그하여 추가
   - "Publish repository" 클릭

4. **Actions에서 빌드 확인**
   - GitHub repository 페이지에서 "Actions" 탭 클릭
   - "Build Windows Executable" workflow 확인
   - 완료되면 "Artifacts" 섹션에서 `DocumentSearcher-Windows` 다운로드

5. **실행 파일 사용**
   - 다운로드한 zip 파일 압축 해제
   - `DocumentSearcher.exe` 실행

---

## 방법 2: Python Portable 사용 (설치 불필요)

**장점**: Windows에 Python 설치 안 해도 됨

### 단계

1. **Python Portable 다운로드**
   - https://www.python.org/ftp/python/3.11.9/python-3.11.9-embed-amd64.zip
   - 다운로드한 파일을 프로젝트 폴더에 압축 해제
   - 폴더 이름을 `python-embed`로 변경

2. **get-pip.py 다운로드**
   - https://bootstrap.pypa.io/get-pip.py
   - 우클릭 → "다른 이름으로 저장" → 프로젝트 폴더에 저장

3. **pip 설치**

   명령 프롬프트에서:
   ```cmd
   cd C:\pass-finder
   python-embed\python.exe get-pip.py
   ```

4. **python???._pth 파일 수정**

   `python-embed\python311._pth` 파일을 메모장으로 열고:
   - 맨 아래에 다음 줄 추가:
   ```
   import site
   ```
   - 저장

5. **실행 파일 생성**

   `build_portable.bat` 파일을 더블 클릭

6. **완료**
   - `dist\DocumentSearcher.exe` 파일 생성됨
   - `python-embed` 폴더는 삭제 가능

---

## 방법 3: 친구/동료 컴퓨터 이용

**장점**: 가장 빠름

### 단계

1. Python이 설치된 Windows 컴퓨터에서 프로젝트 폴더 열기

2. `build_exe.bat` 파일 더블 클릭

3. `dist\DocumentSearcher.exe` 파일만 복사하여 사용

---

## 각 방법 비교

| 방법 | 난이도 | 소요 시간 | Python 설치 필요 |
|-----|--------|----------|----------------|
| GitHub Actions | 쉬움 | 5-10분 | ❌ |
| Python Portable | 보통 | 10-15분 | ❌ |
| 다른 PC 이용 | 매우 쉬움 | 2분 | ✅ (다른 PC에) |

---

## 추천 순서

1. **다른 PC를 사용할 수 있다면** → 방법 3
2. **GitHub 계정이 있다면** → 방법 1
3. **완전히 혼자 해야 한다면** → 방법 2

---

## 문제 해결

### GitHub Actions가 실패하는 경우

- Repository Settings → Actions → General 확인
- "Allow all actions and reusable workflows" 선택
- 다시 push하여 workflow 재실행

### Python Portable에서 pip가 안 되는 경우

1. `python311._pth` 파일에 `import site` 추가했는지 확인
2. 명령 프롬프트를 관리자 권한으로 실행
3. `python-embed\python.exe -m ensurepip` 실행

### 실행 파일이 바이러스로 인식되는 경우

- 정상입니다 (서명되지 않은 실행 파일)
- Windows Defender: "추가 정보" → "실행"
- 백신 프로그램에서 예외 처리 추가

---

## 도움이 필요하면

자세한 내용은:
- `BUILD_WITHOUT_INSTALL.md` - Python Portable 상세 가이드
- `README.md` - 프로젝트 개요
- `GUIDE.md` - 사용법

참고하세요.
