import tkinter as tk
from tkinter import messagebox

class App(tk.Tk):
    def __init__(self):
        super().__init__()
        self.title("Plantilla App")
        self._build_ui()
        self._build_menu()
        self._bind_shortcuts()

    def _build_ui(self):
        self.text = tk.Text(self, width=60, height=15)
        self.text.pack(fill="both", expand=True)

    def _build_menu(self):
        self.menubar = tk.Menu(self); self.config(menu=self.menubar)

        # Archivo
        m_file = tk.Menu(self.menubar, tearoff=0)
        self.menubar.add_cascade(label="Archivo", menu=m_file)
        m_file.add_command(label="Nuevo",   accelerator="Ctrl+N", command=self.cmd_nuevo)
        m_file.add_command(label="Guardar", accelerator="Ctrl+S", command=self.cmd_guardar)
        m_file.add_separator()
        m_file.add_command(label="Salir",   accelerator="Ctrl+Q", command=self.destroy)

        # Ayuda
        m_help = tk.Menu(self.menubar, tearoff=0)
        self.menubar.add_cascade(label="Ayuda", menu=m_help)
        m_help.add_command(label="Acerca de…", command=self.cmd_about)

    def _bind_shortcuts(self):
        self.bind_all("<Control-n>", lambda e: self.cmd_nuevo())
        self.bind_all("<Control-s>", lambda e: self.cmd_guardar())
        self.bind_all("<Control-q>", lambda e: self.destroy())

    # --- Comandos ---
    def cmd_nuevo(self):
        self.text.delete("1.0", "end")

    def cmd_guardar(self):
        contenido = self.text.get("1.0", "end-1c")
        # aquí guardarías a archivo; por ahora, confirmación rápida:
        messagebox.showinfo("Guardar", f"{len(contenido)} caracteres guardados (demo).")

    def cmd_about(self):
        messagebox.showinfo("Acerca de", "Plantilla Tkinter con menús")

if __name__ == "__main__":
    App().mainloop()
