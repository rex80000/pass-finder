"""
테스트 파일 생성 스크립트
Excel과 Word 샘플 파일을 생성합니다.
"""

import os
from openpyxl import Workbook
from docx import Document


def create_sample_excel():
    """샘플 Excel 파일 생성"""
    print("Excel 샘플 파일 생성 중...")

    wb = Workbook()

    # 첫 번째 시트
    ws1 = wb.active
    ws1.title = "계정정보"

    ws1['A1'] = "사용자명"
    ws1['B1'] = "비밀번호"
    ws1['C1'] = "이메일"

    ws1['A2'] = "admin"
    ws1['B2'] = "password123"
    ws1['C2'] = "admin@example.com"

    ws1['A3'] = "user1"
    ws1['B3'] = "user_password"
    ws1['C3'] = "user1@example.com"

    ws1['A4'] = "test"
    ws1['B4'] = "암호1234"
    ws1['C4'] = "test@example.com"

    # 두 번째 시트
    ws2 = wb.create_sheet("서버정보")

    ws2['A1'] = "서버명"
    ws2['B1'] = "접속정보"
    ws2['C1'] = "비고"

    ws2['A2'] = "DB Server"
    ws2['B2'] = "admin/password"
    ws2['C2'] = "데이터베이스 서버"

    ws2['A3'] = "Web Server"
    ws2['B3'] = "root/admin123"
    ws2['C3'] = "웹 서버"

    # 파일 저장
    file_path = "test_files/sample_excel.xlsx"
    wb.save(file_path)
    print(f"Excel 파일 생성 완료: {file_path}")


def create_sample_word():
    """샘플 Word 파일 생성"""
    print("Word 샘플 파일 생성 중...")

    doc = Document()

    doc.add_heading('테스트 문서', 0)

    doc.add_paragraph('이 문서는 검색 기능 테스트를 위한 샘플 문서입니다.')

    doc.add_heading('1. 사용자 계정 정보', level=1)
    doc.add_paragraph('관리자 계정의 password는 admin123입니다.')
    doc.add_paragraph('일반 사용자의 비밀번호는 user456입니다.')

    doc.add_heading('2. 서버 접속 정보', level=1)
    doc.add_paragraph('데이터베이스 서버 암호: db_password')
    doc.add_paragraph('웹 서버 접속 코드: web_access_code')

    # 표 추가
    doc.add_heading('3. 계정 목록', level=1)

    table = doc.add_table(rows=4, cols=3)
    table.style = 'Light Grid Accent 1'

    # 헤더
    header_cells = table.rows[0].cells
    header_cells[0].text = '사용자명'
    header_cells[1].text = '비밀번호'
    header_cells[2].text = '권한'

    # 데이터
    data = [
        ('admin', 'password123', '관리자'),
        ('user1', 'user_password', '일반'),
        ('test', '암호1234', '테스트')
    ]

    for i, (username, password, role) in enumerate(data, start=1):
        row_cells = table.rows[i].cells
        row_cells[0].text = username
        row_cells[1].text = password
        row_cells[2].text = role

    # 파일 저장
    file_path = "test_files/sample_word.docx"
    doc.save(file_path)
    print(f"Word 파일 생성 완료: {file_path}")


def main():
    """메인 함수"""
    # test_files 디렉토리 생성
    os.makedirs("test_files", exist_ok=True)

    # 샘플 파일 생성
    create_sample_excel()
    create_sample_word()

    print("\n모든 테스트 파일 생성 완료!")
    print("test_files 폴더를 확인하세요.")


if __name__ == "__main__":
    main()
