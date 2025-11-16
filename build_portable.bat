@echo off
echo ============================================
echo Python Portable로 실행 파일 생성
echo ============================================
echo.

REM Python Portable 경로 설정
set PYTHON_PATH=python-embed\python.exe

REM Python Portable 존재 확인
if not exist %PYTHON_PATH% (
    echo [오류] Python Portable이 설치되어 있지 않습니다.
    echo.
    echo 다음 단계를 따라주세요:
    echo 1. https://www.python.org/downloads/windows/ 접속
    echo 2. "Windows embeddable package (64-bit)" 다운로드
    echo 3. 다운로드한 zip 파일을 python-embed 폴더에 압축 해제
    echo 4. 이 스크립트를 다시 실행
    echo.
    pause
    exit /b 1
)

echo [1/4] Python Portable 확인 완료
%PYTHON_PATH% --version
echo.

REM pip 확인 및 설치
echo [2/4] pip 확인 중...
%PYTHON_PATH% -m pip --version >nul 2>&1
if %errorlevel% neq 0 (
    echo pip이 설치되어 있지 않습니다.
    echo get-pip.py를 다운로드하여 설치해주세요.
    echo 또는 python-embed\python.exe get-pip.py 실행
    echo.
    pause
    exit /b 1
)
echo pip 확인 완료
echo.

REM 필수 라이브러리 설치
echo [3/4] 필수 라이브러리 설치 중...
%PYTHON_PATH% -m pip install -r requirements.txt
%PYTHON_PATH% -m pip install pyinstaller
echo.

REM 실행 파일 생성
echo [4/4] 실행 파일 생성 중...
%PYTHON_PATH% -m PyInstaller --onefile --windowed --name="DocumentSearcher" main.py

echo.
echo ============================================
echo 빌드 완료!
echo 실행 파일 위치: dist\DocumentSearcher.exe
echo ============================================
echo.
echo 이제 python-embed 폴더는 삭제하셔도 됩니다.
echo DocumentSearcher.exe 파일만 있으면 실행 가능합니다.
echo.

pause
