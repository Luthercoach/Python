import tkinter as tk
from tkinter import colorchooser, messagebox

class App(tk.Tk):
    def __init__(self):
        super().__init__()
        self.title("Demo de menús con colores")
        self.geometry("700x420")
        self._defaults = {
            "bg": "#ffffff",          # fondo
            "fg": "#111111",          # texto
            "selectbackground": "#cde8ff",
            "insertbackground": "#111111",  # color del cursor
        }
        self.colors = dict(self._defaults)  # estado actual

        self._build_ui()
        self._build_menu()
        self._apply_theme(self.colors)

    # ---------- UI ----------
    def _build_ui(self):
        self.text = tk.Text(self, wrap="word", undo=True, font=("Segoe UI", 11))
        self.text.pack(fill="both", expand=True)
        demo = (
            "Hola 👋\n\n"
            "Usa el menú Formato → Colores para cambiar fondo, texto, selección y cursor.\n"
            "Prueba también los temas (Claro/Oscuro) y Restablecer.\n"
        )
        self.text.insert("1.0", demo)

        # Barra de estado simple
        self.status = tk.Label(self, anchor="w", relief="sunken")
        self.status.pack(fill="x", side="bottom")

    # ---------- Menú ----------
    def _build_menu(self):
        menubar = tk.Menu(self)
        self.config(menu=menubar)

        # Archivo
        m_file = tk.Menu(menubar, tearoff=0)
        menubar.add_cascade(label="Archivo", menu=m_file)
        m_file.add_command(label="Acerca de…", command=self._about)
        m_file.add_separator()
        m_file.add_command(label="Salir", accelerator="Ctrl+Q", command=self.destroy)
        self.bind_all("<Control-q>", lambda e: self.destroy())

        # Formato → Colores
        m_fmt = tk.Menu(menubar, tearoff=0)
        menubar.add_cascade(label="Formato", menu=m_fmt)

        m_colors = tk.Menu(m_fmt, tearoff=0)
        m_fmt.add_cascade(label="Colores", menu=m_colors)
        m_colors.add_command(label="Fondo…",        command=lambda: self._pick("bg"))
        m_colors.add_command(label="Texto…",        command=lambda: self._pick("fg"))
        m_colors.add_command(label="Selección…",    command=lambda: self._pick("selectbackground"))
        m_colors.add_command(label="Cursor…",       command=lambda: self._pick("insertbackground"))

        m_fmt.add_separator()
        m_fmt.add_command(label="Tema claro",  command=self._theme_light)
        m_fmt.add_command(label="Tema oscuro", command=self._theme_dark)
        m_fmt.add_separator()
        m_fmt.add_command(label="Restablecer", command=self._reset)

    # ---------- Acciones ----------
    def _apply_theme(self, c):
        self.text.configure(
            bg=c["bg"],
            fg=c["fg"],
            insertbackground=c["insertbackground"],
            selectbackground=c["selectbackground"],
            selectforeground=c["fg"],
            highlightthickness=0,
        )
        # Actualiza barra de estado
        self.status.config(text=f"bg={c['bg']} | fg={c['fg']} | sel={c['selectbackground']} | cursor={c['insertbackground']}")

    def _pick(self, key):
        # ColorChooser devuelve ( (r,g,b), "#hex" ) o (None, None) si cancelas
        _, hexa = colorchooser.askcolor(
            color=self.colors[key],
            title=f"Elige color para {key}"
        )
        if hexa:
            self.colors[key] = hexa
            self._apply_theme(self.colors)

    def _theme_light(self):
        self.colors.update({
            "bg": "#ffffff",
            "fg": "#111111",
            "selectbackground": "#cde8ff",
            "insertbackground": "#111111",
        })
        self._apply_theme(self.colors)

    def _theme_dark(self):
        self.colors.update({
            "bg": "#1e1e1e",
            "fg": "#e6e6e6",
            "selectbackground": "#264f78",
            "insertbackground": "#e6e6e6",
        })
        self._apply_theme(self.colors)

    def _reset(self):
        self.colors = dict(self._defaults)
        self._apply_theme(self.colors)

    def _about(self):
        messagebox.showinfo("Acerca de", "Demo Tkinter · Menús y selector de colores")

if __name__ == "__main__":
    App().mainloop()
