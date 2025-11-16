"""
파일 열기 모듈
검색된 문서를 해당 위치로 열어줍니다.
"""

import os
import subprocess
import platform


class FileOpener:
    """파일 열기 클래스"""

    def __init__(self):
        self.system = platform.system()

    def open_file(self, file_path: str):
        """파일을 기본 프로그램으로 열기"""
        try:
            if self.system == 'Windows':
                os.startfile(file_path)
            elif self.system == 'Darwin':  # macOS
                subprocess.run(['open', file_path])
            else:  # Linux
                subprocess.run(['xdg-open', file_path])
            return True
        except Exception as e:
            print(f"파일 열기 오류: {str(e)}")
            return False

    def open_excel_at_location(self, file_path: str, sheet_name: str, row: int, column: int):
        """
        Excel 파일을 특정 위치로 열기
        Windows에서 Excel이 설치되어 있으면 특정 셀로 이동 가능
        """
        try:
            if self.system == 'Windows':
                # Excel을 COM 객체로 제어할 수 있지만, 단순하게 파일만 열기
                # 특정 셀로 이동은 VBA 또는 COM 객체 필요
                # 여기서는 일단 파일만 열기
                os.startfile(file_path)
                print(f"Excel 파일 열기: {sheet_name} 시트의 {row}행 {column}열로 이동하세요.")
            else:
                self.open_file(file_path)
                print(f"Excel 파일 열기: {sheet_name} 시트의 {row}행 {column}열로 이동하세요.")

            return True

        except Exception as e:
            print(f"Excel 파일 열기 오류: {str(e)}")
            return False

    def open_word_at_location(self, file_path: str, paragraph_index: int = None):
        """
        Word 파일을 특정 위치로 열기
        """
        try:
            self.open_file(file_path)
            if paragraph_index:
                print(f"Word 파일 열기: {paragraph_index}번째 단락으로 이동하세요.")
            return True

        except Exception as e:
            print(f"Word 파일 열기 오류: {str(e)}")
            return False

    def open_pdf_at_page(self, file_path: str, page: int):
        """
        PDF 파일을 특정 페이지로 열기
        """
        try:
            self.open_file(file_path)
            print(f"PDF 파일 열기: {page}페이지로 이동하세요.")
            return True

        except Exception as e:
            print(f"PDF 파일 열기 오류: {str(e)}")
            return False

    def open_txt_at_line(self, file_path: str, line: int):
        """
        텍스트 파일을 특정 줄로 열기
        """
        try:
            self.open_file(file_path)
            print(f"텍스트 파일 열기: {line}번째 줄로 이동하세요.")
            return True

        except Exception as e:
            print(f"텍스트 파일 열기 오류: {str(e)}")
            return False

    def open_search_result(self, search_result):
        """검색 결과를 기반으로 파일 열기"""
        file_type = search_result.file_type
        file_path = search_result.file_path
        extra_info = search_result.extra_info

        try:
            if file_type == 'Excel':
                return self.open_excel_at_location(
                    file_path,
                    extra_info['sheet_name'],
                    extra_info['row'],
                    extra_info['column']
                )

            elif file_type == 'Word':
                paragraph_index = extra_info.get('paragraph_index')
                return self.open_word_at_location(file_path, paragraph_index)

            elif file_type == 'PDF':
                page = extra_info.get('page', 1)
                return self.open_pdf_at_page(file_path, page)

            elif file_type == 'Text':
                line = extra_info.get('line', 1)
                return self.open_txt_at_line(file_path, line)

            else:
                return self.open_file(file_path)

        except Exception as e:
            print(f"파일 열기 오류: {str(e)}")
            return False
