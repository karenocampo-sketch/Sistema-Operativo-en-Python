import tkinter as tk
from tkinter import scrolledtext, simpledialog
import threading
from kernel import Kernel 
# Interfaz gráfica del SO
# tkinter crea la interfaz grafica(botones, ventanas etc)
# scrolledtext: area de texto con scroll
# simpledialog: cuadros de dialogo simples
# threading para hilos, permite seguir procesos sin congelar la interfaz grafica 
# kernel importa la clase kernel


class MiniOSGUI: # clase principal de la GUI donde se construye ventana grafica
    def __init__(self, root):
        self.root = root
        self.root.title("Mini SO CRKO- Interfaz Gráfica")

        # --- Área de salida tipo terminal ---
        self.output_area = scrolledtext.ScrolledText(root, width=80, height=20, wrap=tk.WORD, state='disabled')
        self.output_area.pack(padx=10, pady=10)

        # --- Entrada manual de comandos ---
        frame_cmd = tk.Frame(root)
        frame_cmd.pack(pady=5)

        self.command_entry = tk.Entry(frame_cmd, width=60)
        self.command_entry.pack(side=tk.LEFT, padx=5)
        self.command_entry.bind("<Return>", self.execute_command)

        btn_send = tk.Button(frame_cmd, text="Ejecutar", command=self.execute_command)
        btn_send.pack(side=tk.LEFT)

        # --- Botones de acceso rápido ---
        frame_buttons = tk.Frame(root)
        frame_buttons.pack(pady=10)

        tk.Button(frame_buttons, text="📂 Ver archivos", command=lambda: self.quick_command("ls")).grid(row=0, column=0, padx=5, pady=5)
        tk.Button(frame_buttons, text="➕ Crear archivo", command=self.create_file).grid(row=0, column=1, padx=5, pady=5)
        tk.Button(frame_buttons, text="🗑️ Eliminar archivo", command=self.delete_file).grid(row=0, column=2, padx=5, pady=5)

        tk.Button(frame_buttons, text="⚙️ Ver procesos", command=lambda: self.quick_command("ps")).grid(row=1, column=0, padx=5, pady=5)
        tk.Button(frame_buttons, text="▶️ Iniciar proceso", command=self.start_process).grid(row=1, column=1, padx=5, pady=5)
        tk.Button(frame_buttons, text="⛔ Terminar proceso", command=self.kill_process).grid(row=1, column=2, padx=5, pady=5)

        tk.Button(frame_buttons, text="❓ Ayuda", command=lambda: self.quick_command("help")).grid(row=2, column=0, padx=5, pady=5)
        tk.Button(frame_buttons, text="🧹 Limpiar", command=self.clear_output).grid(row=2, column=1, padx=5, pady=5)
        tk.Button(frame_buttons, text="⏻ Salir", command=self.shutdown).grid(row=2, column=2, padx=5, pady=5)

        # --- Kernel del Mini OS ---
        self.kernel = Kernel()

        # --- Mensaje de bienvenida ---
        self.write_output("Mini SO CRKO......>>>>> Usa los botones o escribe comandos.\n")

    # --- Funciones auxiliares ---
    def write_output(self, text):
        self.output_area.config(state='normal')
        self.output_area.insert(tk.END, text + "\n")
        self.output_area.see(tk.END)
        self.output_area.config(state='disabled')

    def execute_command(self, event=None):
        cmd = self.command_entry.get().strip()
        self.command_entry.delete(0, tk.END)
        self.run_in_thread(cmd)

    def quick_command(self, cmd):
        self.run_in_thread(cmd)

    def run_in_thread(self, cmd):
        if not cmd:
            return
        if cmd in ("exit", "shutdown"):
            self.shutdown()
            return
        threading.Thread(target=self.run_command, args=(cmd,), daemon=True).start()

    def run_command(self, cmd):
        result = self.kernel.run_command(cmd)
        if result:
            self.write_output(result)

    def create_file(self):
        name = simpledialog.askstring("Nuevo archivo", "Nombre del archivo:")
        content = simpledialog.askstring("Contenido", "Escribe el contenido:")
        
        if name and content:
            self.quick_command(f"echo {name} > {content}")

    def delete_file(self):
        name = simpledialog.askstring("Eliminar archivo", "Nombre del archivo:")
        if name:
            self.quick_command(f"delete {name}")

    def start_process(self):
        name = simpledialog.askstring("Nuevo proceso", "Nombre del proceso:")
        if name:
            self.quick_command(f"run {name}")

    def kill_process(self):
        pid = simpledialog.askstring("Terminar proceso", "PID del proceso:")
        if pid and pid.isdigit():
            self.quick_command(f"kill {pid}")

    def clear_output(self):
        self.output_area.config(state='normal')
        self.output_area.delete(1.0, tk.END)
        self.output_area.config(state='disabled')

    def shutdown(self):
        self.write_output("Apagando Mini SO...")
        self.root.quit()

def main():
    root = tk.Tk()
    app = MiniOSGUI(root)
    root.mainloop()

if __name__ == "__main__":
    main()

# --- python main_gui.py corre la interfaz grafica--