import tkinter as tk
from tkinter import ttk, messagebox, filedialog
import tkinter.font as tkfont
from lexer import PythonLexer
from fetcher import fetch_text_from_url, is_probably_python
from utils import detect_filename_from_url
import sys


class HighlighterApp:
    def __init__(self, root):
        self.root = root
        root.title("HW Variant 6 — Python Highlighter")
        self.lexer = PythonLexer()
        self._build_ui()

    def _build_ui(self):
        frm = ttk.Frame(self.root, padding=8)
        frm.pack(fill=tk.BOTH, expand=True)

        top = ttk.Frame(frm)
        top.pack(fill=tk.X, pady=4)

        ttk.Label(top, text="URL:").pack(side=tk.LEFT)
        self.url_var = tk.StringVar()
        url_entry = ttk.Entry(top, textvariable=self.url_var, width=70)
        url_entry.pack(side=tk.LEFT, padx=6, fill=tk.X, expand=True)

        ttk.Button(top, text="Load", command=self.load_from_url).pack(side=tk.LEFT, padx=4)
        ttk.Button(top, text="Open file...", command=self.load_from_file).pack(side=tk.LEFT)

        self.text = tk.Text(frm, wrap='none', undo=True)
        self.text.pack(fill=tk.BOTH, expand=True)

        font = tkfont.Font(
            family="Consolas" if sys.platform == "win32" else "Monospace",
            size=12
        )
        self.text.configure(font=font)

        xsb = ttk.Scrollbar(frm, orient=tk.HORIZONTAL, command=self.text.xview)
        xsb.pack(fill=tk.X)

        ysb = ttk.Scrollbar(frm, orient=tk.VERTICAL, command=self.text.yview)
        ysb.pack(side=tk.RIGHT, fill=tk.Y)

        self.text.configure(xscrollcommand=xsb.set, yscrollcommand=ysb.set)

        self._make_tags()

    def _make_tags(self):
        self.text.tag_configure("KW", foreground="#A020F0")     # ключевые слова
        self.text.tag_configure("S", foreground="#228B22")      # строки
        self.text.tag_configure("TS", foreground="#228B22")     # triple strings
        self.text.tag_configure("C", foreground="#6A9955")      # комментарии
        self.text.tag_configure("BL", foreground="#FF4500")     # builtins
        self.text.tag_configure("NAME", foreground="#D2691E")   # имена
        self.text.tag_configure("OP", foreground="black")       # операторы
        self.text.tag_configure("OT", foreground="black")

        self.text.tag_configure("sel", background="#cce4ff", foreground="black")

    def load_from_url(self):
        url = self.url_var.get().strip()
        if not url:
            messagebox.showinfo("Info", "Введите URL или выберите файл.")
            return
        try:
            text = fetch_text_from_url(url)
            fname = detect_filename_from_url(url)
            self.display_text(text, fname)
        except Exception as e:
            messagebox.showerror("Ошибка загрузки", str(e))

    def load_from_file(self):
        path = filedialog.askopenfilename(
            title="Выберите файл",
            filetypes=[("All files", "*.*")]
        )
        if not path:
            return

        with open(path, "r", encoding="utf-8", errors="replace") as f:
            text = f.read()

        fname = path.split("/")[-1]
        self.display_text(text, fname)

    def display_text(self, text: str, filename: str):
        self.text.config(state=tk.NORMAL)
        self.text.delete("1.0", tk.END)

        self.text.insert("1.0", text)

        if is_probably_python(filename, text):
            for token in self.lexer.tokenize(text):
                start = f"1.0+{token.start}c"
                end = f"1.0+{token.end}c"
                self.text.tag_add(token.type, start, end)

            self.text.tag_raise("KW")
            self.text.tag_raise("BL")
            self.text.tag_raise("NAME")
            self.text.tag_raise("OP")
            self.text.tag_raise("OT")
            self.text.tag_raise("C")

        self.root.title(f"HW V6 — {filename}")

if __name__ == "__main__":
    root = tk.Tk()
    app = HighlighterApp(root)
    root.geometry("900x600")
    root.mainloop()
