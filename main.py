"""
문서 검색 및 편집 프로그램
Excel, Word, PDF, txt 파일에서 키워드를 검색하고 편집할 수 있습니다.
"""

import tkinter as tk
from tkinter import ttk, filedialog, messagebox
import threading
import os

from document_searcher import DocumentSearcher, SearchResult
from document_editor import DocumentEditor
from file_opener import FileOpener


class DocumentSearchApp:
    """문서 검색 및 편집 GUI 애플리케이션"""

    def __init__(self, root):
        self.root = root
        self.root.title("문서 검색 및 편집 프로그램")
        self.root.geometry("1200x700")

        # 모듈 초기화
        self.searcher = DocumentSearcher()
        self.editor = DocumentEditor()
        self.opener = FileOpener()

        # 검색 결과 저장
        self.search_results = []

        # UI 구성
        self.setup_ui()

    def setup_ui(self):
        """UI 구성"""

        # 상단 검색 영역
        search_frame = ttk.LabelFrame(self.root, text="검색 설정", padding=10)
        search_frame.pack(fill=tk.X, padx=10, pady=5)

        # 경로 선택
        path_frame = ttk.Frame(search_frame)
        path_frame.pack(fill=tk.X, pady=5)

        ttk.Label(path_frame, text="검색 경로:").pack(side=tk.LEFT, padx=5)
        self.path_entry = ttk.Entry(path_frame, width=60)
        self.path_entry.pack(side=tk.LEFT, padx=5, fill=tk.X, expand=True)

        ttk.Button(path_frame, text="찾아보기", command=self.browse_directory).pack(side=tk.LEFT, padx=5)

        # 키워드 입력
        keyword_frame = ttk.Frame(search_frame)
        keyword_frame.pack(fill=tk.X, pady=5)

        ttk.Label(keyword_frame, text="검색 키워드:").pack(side=tk.LEFT, padx=5)
        self.keyword_entry = ttk.Entry(keyword_frame, width=60)
        self.keyword_entry.pack(side=tk.LEFT, padx=5, fill=tk.X, expand=True)
        ttk.Label(keyword_frame, text="(쉼표로 구분)").pack(side=tk.LEFT, padx=5)

        # 검색 버튼
        button_frame = ttk.Frame(search_frame)
        button_frame.pack(fill=tk.X, pady=5)

        ttk.Button(button_frame, text="검색 시작", command=self.start_search).pack(side=tk.LEFT, padx=5)
        ttk.Button(button_frame, text="결과 초기화", command=self.clear_results).pack(side=tk.LEFT, padx=5)

        # 진행 상태 표시
        self.progress_label = ttk.Label(search_frame, text="대기 중...")
        self.progress_label.pack(pady=5)

        self.progress_bar = ttk.Progressbar(search_frame, mode='indeterminate')
        self.progress_bar.pack(fill=tk.X, padx=5, pady=5)

        # 검색 결과 영역
        result_frame = ttk.LabelFrame(self.root, text="검색 결과", padding=10)
        result_frame.pack(fill=tk.BOTH, expand=True, padx=10, pady=5)

        # 결과 테이블
        self.setup_result_table(result_frame)

        # 하단 버튼 영역
        bottom_frame = ttk.Frame(self.root)
        bottom_frame.pack(fill=tk.X, padx=10, pady=5)

        ttk.Button(bottom_frame, text="선택 항목 열기", command=self.open_selected_file).pack(side=tk.LEFT, padx=5)
        ttk.Button(bottom_frame, text="선택 항목 편집", command=self.edit_selected_item).pack(side=tk.LEFT, padx=5)
        ttk.Button(bottom_frame, text="종료", command=self.root.quit).pack(side=tk.RIGHT, padx=5)

    def setup_result_table(self, parent):
        """검색 결과 테이블 구성"""

        # 테이블 프레임
        table_frame = ttk.Frame(parent)
        table_frame.pack(fill=tk.BOTH, expand=True)

        # 스크롤바
        scrollbar_y = ttk.Scrollbar(table_frame, orient=tk.VERTICAL)
        scrollbar_y.pack(side=tk.RIGHT, fill=tk.Y)

        scrollbar_x = ttk.Scrollbar(table_frame, orient=tk.HORIZONTAL)
        scrollbar_x.pack(side=tk.BOTTOM, fill=tk.X)

        # Treeview (테이블)
        columns = ("파일명", "파일 타입", "키워드", "위치", "내용")
        self.result_tree = ttk.Treeview(
            table_frame,
            columns=columns,
            show='tree headings',
            yscrollcommand=scrollbar_y.set,
            xscrollcommand=scrollbar_x.set
        )

        scrollbar_y.config(command=self.result_tree.yview)
        scrollbar_x.config(command=self.result_tree.xview)

        # 컬럼 설정
        self.result_tree.column("#0", width=0, stretch=tk.NO)
        self.result_tree.column("파일명", width=200, anchor=tk.W)
        self.result_tree.column("파일 타입", width=80, anchor=tk.CENTER)
        self.result_tree.column("키워드", width=100, anchor=tk.W)
        self.result_tree.column("위치", width=250, anchor=tk.W)
        self.result_tree.column("내용", width=400, anchor=tk.W)

        # 헤더 설정
        for col in columns:
            self.result_tree.heading(col, text=col, anchor=tk.W)

        self.result_tree.pack(fill=tk.BOTH, expand=True)

        # 더블 클릭 이벤트
        self.result_tree.bind("<Double-1>", lambda event: self.open_selected_file())

    def browse_directory(self):
        """디렉토리 선택 다이얼로그"""
        directory = filedialog.askdirectory()
        if directory:
            self.path_entry.delete(0, tk.END)
            self.path_entry.insert(0, directory)

    def start_search(self):
        """검색 시작"""
        directory = self.path_entry.get().strip()
        keywords_str = self.keyword_entry.get().strip()

        if not directory:
            messagebox.showwarning("입력 오류", "검색 경로를 입력해주세요.")
            return

        if not keywords_str:
            messagebox.showwarning("입력 오류", "검색 키워드를 입력해주세요.")
            return

        if not os.path.exists(directory):
            messagebox.showerror("경로 오류", "존재하지 않는 경로입니다.")
            return

        # 키워드 파싱 (쉼표로 구분)
        keywords = [k.strip() for k in keywords_str.split(',') if k.strip()]

        if not keywords:
            messagebox.showwarning("입력 오류", "유효한 키워드를 입력해주세요.")
            return

        # 기존 결과 초기화
        self.clear_results()

        # 검색 스레드 시작
        self.progress_label.config(text="검색 중...")
        self.progress_bar.start()

        search_thread = threading.Thread(
            target=self.perform_search,
            args=(directory, keywords),
            daemon=True
        )
        search_thread.start()

    def perform_search(self, directory, keywords):
        """실제 검색 수행 (별도 스레드)"""
        try:
            results = self.searcher.search_directory(directory, keywords)
            self.search_results = results

            # UI 업데이트는 메인 스레드에서
            self.root.after(0, self.update_results, results)

        except Exception as e:
            self.root.after(0, self.show_error, f"검색 중 오류 발생: {str(e)}")

        finally:
            self.root.after(0, self.search_complete)

    def update_results(self, results):
        """검색 결과 테이블 업데이트"""
        for result in results:
            result_dict = result.to_dict()

            self.result_tree.insert(
                "",
                tk.END,
                values=(
                    result_dict['file_name'],
                    result_dict['file_type'],
                    result_dict['keyword'],
                    result_dict['location'],
                    result_dict['content']
                )
            )

        self.progress_label.config(text=f"검색 완료: {len(results)}개 항목 발견")

    def search_complete(self):
        """검색 완료 처리"""
        self.progress_bar.stop()

    def clear_results(self):
        """검색 결과 초기화"""
        for item in self.result_tree.get_children():
            self.result_tree.delete(item)

        self.search_results = []
        self.progress_label.config(text="대기 중...")

    def open_selected_file(self):
        """선택된 파일 열기"""
        selection = self.result_tree.selection()

        if not selection:
            messagebox.showwarning("선택 오류", "열려는 항목을 선택해주세요.")
            return

        # 첫 번째 선택 항목
        item_id = selection[0]
        item_index = self.result_tree.index(item_id)

        if 0 <= item_index < len(self.search_results):
            result = self.search_results[item_index]
            self.opener.open_search_result(result)

    def edit_selected_item(self):
        """선택된 항목 편집"""
        selection = self.result_tree.selection()

        if not selection:
            messagebox.showwarning("선택 오류", "편집할 항목을 선택해주세요.")
            return

        # 첫 번째 선택 항목
        item_id = selection[0]
        item_index = self.result_tree.index(item_id)

        if 0 <= item_index < len(self.search_results):
            result = self.search_results[item_index]

            # PDF는 편집 불가
            if result.file_type == 'PDF':
                messagebox.showinfo("편집 불가", "PDF 파일은 직접 편집할 수 없습니다.")
                return

            # 편집 다이얼로그
            self.show_edit_dialog(result, item_id, item_index)

    def show_edit_dialog(self, result, item_id, item_index):
        """편집 다이얼로그 표시"""
        dialog = tk.Toplevel(self.root)
        dialog.title("내용 편집")
        dialog.geometry("600x300")
        dialog.transient(self.root)
        dialog.grab_set()

        # 현재 내용 표시
        ttk.Label(dialog, text="현재 내용:", font=('Arial', 10, 'bold')).pack(pady=10)

        current_text = tk.Text(dialog, height=5, wrap=tk.WORD)
        current_text.pack(fill=tk.BOTH, padx=10, pady=5, expand=True)

        # Excel의 경우 셀 내용만 표시
        if result.file_type == 'Excel':
            display_content = result.extra_info.get('cell_content', result.content)
        else:
            display_content = result.content

        current_text.insert('1.0', display_content)
        current_text.config(state=tk.DISABLED)

        # 새 내용 입력
        ttk.Label(dialog, text="새 내용:", font=('Arial', 10, 'bold')).pack(pady=10)

        new_text = tk.Text(dialog, height=5, wrap=tk.WORD)
        new_text.pack(fill=tk.BOTH, padx=10, pady=5, expand=True)
        new_text.insert('1.0', display_content)

        # 버튼
        button_frame = ttk.Frame(dialog)
        button_frame.pack(pady=10)

        def save_changes():
            new_content = new_text.get('1.0', tk.END).strip()

            if not new_content:
                messagebox.showwarning("입력 오류", "내용을 입력해주세요.")
                return

            # 편집 수행
            success = self.editor.update_document(result, new_content)

            if success:
                messagebox.showinfo("성공", "내용이 업데이트되었습니다.")

                # 테이블 업데이트
                if result.file_type == 'Excel':
                    # Excel은 우측 셀 내용도 포함
                    right_cell = result.extra_info.get('right_cell_content', '')
                    updated_display = new_content
                    if right_cell:
                        updated_display += f" | {right_cell}"
                else:
                    updated_display = new_content

                values = self.result_tree.item(item_id)['values']
                values[4] = updated_display  # 내용 컬럼 업데이트

                self.result_tree.item(item_id, values=values)

                # 검색 결과도 업데이트
                if result.file_type == 'Excel':
                    result.extra_info['cell_content'] = new_content
                    result.content = updated_display
                else:
                    result.content = new_content

                dialog.destroy()
            else:
                messagebox.showerror("오류", "내용 업데이트에 실패했습니다.")

        ttk.Button(button_frame, text="저장", command=save_changes).pack(side=tk.LEFT, padx=5)
        ttk.Button(button_frame, text="취소", command=dialog.destroy).pack(side=tk.LEFT, padx=5)

    def show_error(self, message):
        """에러 메시지 표시"""
        messagebox.showerror("오류", message)
        self.progress_label.config(text="오류 발생")


def main():
    """메인 함수"""
    root = tk.Tk()
    app = DocumentSearchApp(root)
    root.mainloop()


if __name__ == "__main__":
    main()
