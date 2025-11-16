@echo off
echo ============================================
echo 문서 검색 프로그램 빌드 스크립트
echo ============================================
echo.

echo [1/3] PyInstaller 설치 확인...
pip show pyinstaller >nul 2>&1
if %errorlevel% neq 0 (
    echo PyInstaller가 설치되어 있지 않습니다. 설치 중...
    pip install pyinstaller
) else (
    echo PyInstaller가 이미 설치되어 있습니다.
)
echo.

echo [2/3] 필수 라이브러리 설치...
pip install -r requirements.txt
echo.

echo [3/3] 실행 파일 생성 중...
pyinstaller --onefile --windowed --name="DocumentSearcher" --icon=NONE main.py

echo.
echo ============================================
echo 빌드 완료!
echo 실행 파일 위치: dist\DocumentSearcher.exe
echo ============================================
echo.

pause
