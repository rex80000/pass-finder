"""
문서 검색 엔진 모듈
Excel, Word, PDF, txt 파일에서 키워드를 검색합니다.
"""

import os
import re
from pathlib import Path
from typing import List, Dict, Any
import openpyxl
from openpyxl.utils import get_column_letter
from docx import Document
import PyPDF2


class SearchResult:
    """검색 결과를 저장하는 클래스"""
    def __init__(self, file_path: str, file_type: str, keyword: str,
                 location: str, content: str, extra_info: Dict = None):
        self.file_path = file_path
        self.file_type = file_type
        self.keyword = keyword
        self.location = location
        self.content = content
        self.extra_info = extra_info or {}

    def to_dict(self):
        """딕셔너리 형태로 반환"""
        return {
            'file_path': self.file_path,
            'file_name': os.path.basename(self.file_path),
            'file_type': self.file_type,
            'keyword': self.keyword,
            'location': self.location,
            'content': self.content,
            'extra_info': self.extra_info
        }


class DocumentSearcher:
    """문서 검색 클래스"""

    def __init__(self):
        self.supported_extensions = {
            '.xlsx': self.search_excel,
            '.xls': self.search_excel,
            '.docx': self.search_word,
            '.doc': self.search_word,
            '.pdf': self.search_pdf,
            '.txt': self.search_txt
        }

    def search_directory(self, directory: str, keywords: List[str], stop_event=None) -> List[SearchResult]:
        """디렉토리 내의 모든 문서를 검색"""
        results = []
        directory_path = Path(directory)

        if not directory_path.exists():
            raise ValueError(f"디렉토리를 찾을 수 없습니다: {directory}")

        # 모든 파일 순회
        for file_path in directory_path.rglob('*'):
            # 중단 확인
            if stop_event and stop_event.is_set():
                break

            if file_path.is_file():
                extension = file_path.suffix.lower()
                if extension in self.supported_extensions:
                    try:
                        search_func = self.supported_extensions[extension]
                        file_results = search_func(str(file_path), keywords, stop_event)
                        results.extend(file_results)
                    except Exception as e:
                        print(f"파일 검색 오류 ({file_path}): {str(e)}")

        return results

    def search_specific_files(self, file_paths: List[str], keywords: List[str], stop_event=None) -> List[SearchResult]:
        """특정 파일들에서만 키워드 검색"""
        results = []

        for file_path in file_paths:
            # 중단 확인
            if stop_event and stop_event.is_set():
                break

            extension = Path(file_path).suffix.lower()
            if extension in self.supported_extensions:
                try:
                    search_func = self.supported_extensions[extension]
                    file_results = search_func(file_path, keywords, stop_event)
                    results.extend(file_results)
                except Exception as e:
                    print(f"파일 검색 오류 ({file_path}): {str(e)}")

        return results

    def search_excel(self, file_path: str, keywords: List[str], stop_event=None) -> List[SearchResult]:
        """Excel 파일 검색"""
        results = []

        try:
            workbook = openpyxl.load_workbook(file_path, data_only=True)

            for sheet_name in workbook.sheetnames:
                # 중단 확인
                if stop_event and stop_event.is_set():
                    break

                sheet = workbook[sheet_name]

                for row_idx, row in enumerate(sheet.iter_rows(values_only=False), start=1):
                    # 중단 확인
                    if stop_event and stop_event.is_set():
                        break

                    for col_idx, cell in enumerate(row, start=1):
                        if cell.value is None:
                            continue

                        cell_text = str(cell.value)

                        # 각 키워드에 대해 검색
                        for keyword in keywords:
                            if keyword.lower() in cell_text.lower():
                                # 현재 셀 내용
                                content = cell_text

                                # 우측 열 내용 가져오기
                                right_cell_value = ""
                                if col_idx < len(row):
                                    right_cell = sheet.cell(row=row_idx, column=col_idx + 1)
                                    if right_cell.value:
                                        right_cell_value = str(right_cell.value)

                                # 위치 정보
                                location = f"Sheet: {sheet_name}, Row: {row_idx}, Column: {get_column_letter(col_idx)}"

                                # 전체 문구 (현재 셀 + 우측 셀)
                                full_content = content
                                if right_cell_value:
                                    full_content += f" | {right_cell_value}"

                                result = SearchResult(
                                    file_path=file_path,
                                    file_type='Excel',
                                    keyword=keyword,
                                    location=location,
                                    content=full_content,
                                    extra_info={
                                        'sheet_name': sheet_name,
                                        'row': row_idx,
                                        'column': col_idx,
                                        'column_letter': get_column_letter(col_idx),
                                        'cell_content': content,
                                        'right_cell_content': right_cell_value
                                    }
                                )
                                results.append(result)

            workbook.close()
        except Exception as e:
            print(f"Excel 파일 읽기 오류 ({file_path}): {str(e)}")

        return results

    def search_word(self, file_path: str, keywords: List[str], stop_event=None) -> List[SearchResult]:
        """Word 파일 검색"""
        results = []

        try:
            doc = Document(file_path)

            # 단락별로 검색
            for para_idx, paragraph in enumerate(doc.paragraphs, start=1):
                # 중단 확인
                if stop_event and stop_event.is_set():
                    break
                text = paragraph.text

                if not text.strip():
                    continue

                # 각 키워드에 대해 검색
                for keyword in keywords:
                    if keyword.lower() in text.lower():
                        location = f"Paragraph: {para_idx}"

                        result = SearchResult(
                            file_path=file_path,
                            file_type='Word',
                            keyword=keyword,
                            location=location,
                            content=text,
                            extra_info={
                                'paragraph_index': para_idx
                            }
                        )
                        results.append(result)

            # 표(Table) 검색
            for table_idx, table in enumerate(doc.tables, start=1):
                # 중단 확인
                if stop_event and stop_event.is_set():
                    break

                for row_idx, row in enumerate(table.rows, start=1):
                    # 중단 확인
                    if stop_event and stop_event.is_set():
                        break

                    for col_idx, cell in enumerate(row.cells, start=1):
                        text = cell.text

                        if not text.strip():
                            continue

                        for keyword in keywords:
                            if keyword.lower() in text.lower():
                                location = f"Table: {table_idx}, Row: {row_idx}, Column: {col_idx}"

                                result = SearchResult(
                                    file_path=file_path,
                                    file_type='Word',
                                    keyword=keyword,
                                    location=location,
                                    content=text,
                                    extra_info={
                                        'table_index': table_idx,
                                        'row': row_idx,
                                        'column': col_idx
                                    }
                                )
                                results.append(result)

        except Exception as e:
            print(f"Word 파일 읽기 오류 ({file_path}): {str(e)}")

        return results

    def search_pdf(self, file_path: str, keywords: List[str], stop_event=None) -> List[SearchResult]:
        """PDF 파일 검색"""
        results = []

        try:
            with open(file_path, 'rb') as file:
                pdf_reader = PyPDF2.PdfReader(file)

                for page_num in range(len(pdf_reader.pages)):
                    # 중단 확인
                    if stop_event and stop_event.is_set():
                        break
                    page = pdf_reader.pages[page_num]
                    text = page.extract_text()

                    if not text.strip():
                        continue

                    # 줄 단위로 나누기
                    lines = text.split('\n')

                    for line_idx, line in enumerate(lines, start=1):
                        if not line.strip():
                            continue

                        # 각 키워드에 대해 검색
                        for keyword in keywords:
                            if keyword.lower() in line.lower():
                                location = f"Page: {page_num + 1}, Line: {line_idx}"

                                result = SearchResult(
                                    file_path=file_path,
                                    file_type='PDF',
                                    keyword=keyword,
                                    location=location,
                                    content=line.strip(),
                                    extra_info={
                                        'page': page_num + 1,
                                        'line': line_idx
                                    }
                                )
                                results.append(result)

        except Exception as e:
            print(f"PDF 파일 읽기 오류 ({file_path}): {str(e)}")

        return results

    def search_txt(self, file_path: str, keywords: List[str], stop_event=None) -> List[SearchResult]:
        """텍스트 파일 검색"""
        results = []

        try:
            # 다양한 인코딩 시도
            encodings = ['utf-8', 'cp949', 'euc-kr', 'latin-1']
            content = None

            for encoding in encodings:
                try:
                    with open(file_path, 'r', encoding=encoding) as file:
                        content = file.read()
                    break
                except UnicodeDecodeError:
                    continue

            if content is None:
                print(f"텍스트 파일 인코딩 오류: {file_path}")
                return results

            lines = content.split('\n')

            for line_num, line in enumerate(lines, start=1):
                # 중단 확인
                if stop_event and stop_event.is_set():
                    break

                if not line.strip():
                    continue

                # 각 키워드에 대해 검색
                for keyword in keywords:
                    if keyword.lower() in line.lower():
                        location = f"Line: {line_num}"

                        result = SearchResult(
                            file_path=file_path,
                            file_type='Text',
                            keyword=keyword,
                            location=location,
                            content=line.strip(),
                            extra_info={
                                'line': line_num
                            }
                        )
                        results.append(result)

        except Exception as e:
            print(f"텍스트 파일 읽기 오류 ({file_path}): {str(e)}")

        return results
