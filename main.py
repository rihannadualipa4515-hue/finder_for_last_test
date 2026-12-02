import tkinter as tk
from tkinter import ttk, messagebox
from pathlib import Path
from search_engine import TextSearchEngine

APP_DIR = Path(__file__).resolve().parent
TEXT_FILE = APP_DIR / "data" / "text.txt"

class FinderApp:
    def __init__(self, root):
        self.root = root
        self.root.title("Text Finder")
        self.root.geometry("570x560")
        self.root.minsize(440, 420)
        self.root.configure(bg="#f3f5f8")

        self.engine = TextSearchEngine(TEXT_FILE)
        self.query = tk.StringVar()
        self.after_id = None

        self._build_ui()
        self._load_file()
        self.query.trace_add("write", self._on_query_change)
        self.root.protocol("WM_DELETE_WINDOW", self._on_close)

    def _build_ui(self):
        style = ttk.Style()
        try:
            style.theme_use("clam")
        except tk.TclError:
            pass
        style.configure("TButton", padding=(7, 5), font=("Segoe UI", 9))
        style.configure("TLabel", background="#f3f5f8", font=("Segoe UI", 9))
        style.configure("Header.TLabel", font=("Segoe UI", 13, "bold"))
        style.configure("Count.TLabel", foreground="#355c9a", font=("Segoe UI", 9, "bold"))

        outer = ttk.Frame(self.root, padding=10)
        outer.pack(fill="both", expand=True)

        top = ttk.Frame(outer)
        top.pack(fill="x", pady=(0, 7))
        ttk.Label(top, text="TEXT FINDER", style="Header.TLabel").pack(side="left")
        ttk.Button(top, text="Reload text.txt", command=self._load_file).pack(side="right")

        ttk.Label(outer, text="Virtual keyboard").pack(anchor="w", pady=(0, 4))
        keyboard = ttk.Frame(outer)
        keyboard.pack(fill="x", pady=(0, 8))

        rows = ["QWERTYUIOP", "ASDFGHJKL", "ZXCVBNM"]
        for row_text in rows:
            row = ttk.Frame(keyboard)
            row.pack(anchor="center", pady=2)
            for char in row_text:
                ttk.Button(row, text=char, width=3,
                           command=lambda c=char: self._insert(c.lower())).pack(side="left", padx=1)

        bottom_keys = ttk.Frame(keyboard)
        bottom_keys.pack(anchor="center", pady=2)
        ttk.Button(bottom_keys, text="Space", width=9,
                   command=lambda: self._insert(" ")).pack(side="left", padx=2)
        ttk.Button(bottom_keys, text="Backspace", width=10,
                   command=self._backspace).pack(side="left", padx=2)
        ttk.Button(bottom_keys, text="Clear", width=8,
                   command=lambda: self.query.set("")).pack(side="left", padx=2)

        ttk.Label(outer, text="Search words or a phrase").pack(anchor="w")
        entry = ttk.Entry(outer, textvariable=self.query, font=("Segoe UI", 11))
        entry.pack(fill="x", pady=(4, 8))
        entry.focus_set()

        result_header = ttk.Frame(outer)
        result_header.pack(fill="x", pady=(0, 4))
        ttk.Label(result_header, text="Results").pack(side="left")
        self.count_label = ttk.Label(result_header, text="0 matches", style="Count.TLabel")
        self.count_label.pack(side="right")

        result_frame = ttk.Frame(outer)
        result_frame.pack(fill="both", expand=True)
        self.results = tk.Text(
            result_frame, wrap="word", font=("Segoe UI", 10),
            bg="white", fg="#20242a", relief="solid", bd=1,
            padx=8, pady=7, state="disabled"
        )
        scrollbar = ttk.Scrollbar(result_frame, orient="vertical", command=self.results.yview)
        self.results.configure(yscrollcommand=scrollbar.set)
        self.results.pack(side="left", fill="both", expand=True)
        scrollbar.pack(side="right", fill="y")
        self.results.tag_configure("match", background="#fff0a8", foreground="#111111")
        self.results.tag_configure("number", foreground="#355c9a", font=("Segoe UI", 9, "bold"))
        self.results.tag_configure("muted", foreground="#777777")

        self.status = ttk.Label(outer, text="Ready", foreground="#666666")
        self.status.pack(anchor="w", pady=(6, 0))

    def _load_file(self):
        try:
            count = self.engine.load()
            self.status.config(text=f"Loaded {count} lines from {TEXT_FILE.name}")
            self._search()
        except (OSError, UnicodeError) as exc:
            messagebox.showerror("Could not load text.txt", str(exc))
            self.status.config(text="Could not load data/text.txt")

    def _insert(self, value):
        self.query.set(self.query.get() + value)

    def _backspace(self):
        self.query.set(self.query.get()[:-1])

    def _on_query_change(self, *_):
        if self.after_id:
            self.root.after_cancel(self.after_id)
        self.after_id = self.root.after(100, self._search)

    def _search(self):
        self.after_id = None
        term = self.query.get().strip()
        self.results.configure(state="normal")
        self.results.delete("1.0", "end")

        if not term:
            self.count_label.config(text="0 matches")
            self.results.insert("end", "Type a word or phrase to search in data/text.txt.", "muted")
            self.results.configure(state="disabled")
            return

        matches = self.engine.search(term)
        self.count_label.config(text=f"{len(matches)} matches")
        if not matches:
            self.results.insert("end", "No matching lines found.", "muted")
        else:
            for index, line in enumerate(matches, 1):
                start = self.results.index("end-1c")
                self.results.insert("end", f"{index}. ", "number")
                self.results.insert("end", line + "\n\n")
                self._highlight_term(term, self.results.index("end-1c"), start)
        self.results.configure(state="disabled")

    def _highlight_term(self, term, end_index, start_index):
        # Highlight all case-insensitive occurrences in the newly inserted result.
        content = self.results.get(start_index, end_index)
        folded_content = content.casefold()
        folded_term = term.casefold()
        pos = 0
        while True:
            found = folded_content.find(folded_term, pos)
            if found < 0:
                break
            a = self.results.index(f"{start_index}+{found}c")
            b = self.results.index(f"{a}+{len(term)}c")
            self.results.tag_add("match", a, b)
            pos = found + max(1, len(folded_term))

    def _on_close(self):
        self.root.destroy()

def main():
    root = tk.Tk()
    FinderApp(root)
    root.mainloop()

if __name__ == "__main__":
    main()
