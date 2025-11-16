"""
문서 편집 모듈
검색된 문구를 편집하고 저장합니다.
"""

import os
import openpyxl
from docx import Document
import PyPDF2


class DocumentEditor:
    """문서 편집 클래스"""

    def update_excel(self, file_path: str, sheet_name: str, row: int, column: int,
                     old_text: str, new_text: str) -> bool:
        """Excel 파일의 특정 셀 내용 업데이트"""
        try:
            workbook = openpyxl.load_workbook(file_path)
            sheet = workbook[sheet_name]

            cell = sheet.cell(row=row, column=column)
            current_value = str(cell.value) if cell.value else ""

            # 텍스트 교체
            updated_value = current_value.replace(old_text, new_text)
            cell.value = updated_value

            workbook.save(file_path)
            workbook.close()

            return True

        except Exception as e:
            print(f"Excel 파일 업데이트 오류: {str(e)}")
            return False

    def update_word(self, file_path: str, paragraph_index: int,
                    old_text: str, new_text: str) -> bool:
        """Word 파일의 특정 단락 내용 업데이트"""
        try:
            doc = Document(file_path)

            # 단락 인덱스는 1부터 시작하므로 -1
            if 0 <= paragraph_index - 1 < len(doc.paragraphs):
                paragraph = doc.paragraphs[paragraph_index - 1]

                # runs를 통해 서식을 보존하면서 텍스트 교체
                full_text = paragraph.text
                if old_text in full_text:
                    new_full_text = full_text.replace(old_text, new_text)

                    # 모든 runs의 텍스트를 지우고 첫 번째 run에 새 텍스트 설정
                    for run in paragraph.runs:
                        run.text = ''

                    if paragraph.runs:
                        paragraph.runs[0].text = new_full_text
                    else:
                        paragraph.add_run(new_full_text)

                doc.save(file_path)
                return True
            else:
                print(f"단락 인덱스가 범위를 벗어났습니다: {paragraph_index}")
                return False

        except Exception as e:
            print(f"Word 파일 업데이트 오류: {str(e)}")
            return False

    def update_word_table(self, file_path: str, table_index: int, row: int, column: int,
                          old_text: str, new_text: str) -> bool:
        """Word 파일의 표 내용 업데이트"""
        try:
            doc = Document(file_path)

            if 0 <= table_index - 1 < len(doc.tables):
                table = doc.tables[table_index - 1]

                if 0 <= row - 1 < len(table.rows):
                    table_row = table.rows[row - 1]

                    if 0 <= column - 1 < len(table_row.cells):
                        cell = table_row.cells[column - 1]
                        cell.text = cell.text.replace(old_text, new_text)

                        doc.save(file_path)
                        return True

            print(f"표 위치를 찾을 수 없습니다.")
            return False

        except Exception as e:
            print(f"Word 표 업데이트 오류: {str(e)}")
            return False

    def update_txt(self, file_path: str, line_number: int,
                   old_text: str, new_text: str) -> bool:
        """텍스트 파일의 특정 줄 내용 업데이트"""
        try:
            # 파일 읽기
            encodings = ['utf-8', 'cp949', 'euc-kr', 'latin-1']
            content = None
            used_encoding = 'utf-8'

            for encoding in encodings:
                try:
                    with open(file_path, 'r', encoding=encoding) as file:
                        content = file.read()
                    used_encoding = encoding
                    break
                except UnicodeDecodeError:
                    continue

            if content is None:
                print(f"텍스트 파일 인코딩 오류: {file_path}")
                return False

            lines = content.split('\n')

            # 줄 번호는 1부터 시작
            if 0 <= line_number - 1 < len(lines):
                lines[line_number - 1] = lines[line_number - 1].replace(old_text, new_text)

                # 파일 쓰기
                with open(file_path, 'w', encoding=used_encoding) as file:
                    file.write('\n'.join(lines))

                return True
            else:
                print(f"줄 번호가 범위를 벗어났습니다: {line_number}")
                return False

        except Exception as e:
            print(f"텍스트 파일 업데이트 오류: {str(e)}")
            return False

    def update_document(self, search_result, new_text: str) -> bool:
        """검색 결과를 기반으로 문서 업데이트"""
        file_type = search_result.file_type
        file_path = search_result.file_path
        old_text = search_result.content
        extra_info = search_result.extra_info

        try:
            if file_type == 'Excel':
                # Excel 셀의 경우, 우측 셀 내용이 포함되어 있을 수 있으므로 순수 셀 내용만 사용
                cell_content = extra_info.get('cell_content', old_text)
                return self.update_excel(
                    file_path,
                    extra_info['sheet_name'],
                    extra_info['row'],
                    extra_info['column'],
                    cell_content,
                    new_text
                )

            elif file_type == 'Word':
                if 'table_index' in extra_info:
                    return self.update_word_table(
                        file_path,
                        extra_info['table_index'],
                        extra_info['row'],
                        extra_info['column'],
                        old_text,
                        new_text
                    )
                else:
                    return self.update_word(
                        file_path,
                        extra_info['paragraph_index'],
                        old_text,
                        new_text
                    )

            elif file_type == 'Text':
                return self.update_txt(
                    file_path,
                    extra_info['line'],
                    old_text,
                    new_text
                )

            elif file_type == 'PDF':
                print("PDF 파일은 직접 편집할 수 없습니다. 원본 파일을 수정해주세요.")
                return False

            else:
                print(f"지원하지 않는 파일 형식입니다: {file_type}")
                return False

        except Exception as e:
            print(f"문서 업데이트 오류: {str(e)}")
            return False
