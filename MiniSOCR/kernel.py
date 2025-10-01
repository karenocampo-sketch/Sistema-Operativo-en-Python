# kernel.py -- núcleo de nuestro "OS" en Python

from filesystem import FileSystem
from processmanager import ProcessManager # pyright: ignore[reportMissingImports]
import queue
# se conecta a sistema d earchivos y sistema de procesos, queue: cola de procesos
class Kernel:

    # clase kernel: interpreta comandos y conecta los sistemas de archivos y gestor de procesos
    def __init__(self):
        self.console_queue = queue.Queue()
        self.fs = FileSystem()
        self.pm = ProcessManager(self.console_queue)

    def get_console_queue(self):
        return self.console_queue
    # permite la consulta de la cola de procesos 

    # Métodos de ayuda para consola y GUI metodo principal que interpreta comandos de consola 
    # y devuelve un string con la salida
    def run_command(self, cmd):
        parts = cmd.split()
        if not parts:
            return
        c = parts[0].lower()
        if c == "ls": # lista archivos
            return "Archivos: " + ", ".join(self.fs.list_files())
        elif c == "cat" and len(parts) > 1: #muestra contenido de archivos
            content = self.fs.read_file(parts[1])
            return f"--- {parts[1]} ---\n{content}\n--- fin ---" if content else "Archivo no encontrado."
        elif c == "echo" and len(parts) >= 3: #echo escribe un archivo
            filename, text = parts[1], " ".join(parts[2:])
            self.fs.write_file(filename, text)
            return f"Archivo '{filename}' guardado."
        elif c == "delete" and len(parts) > 1:
            ok = self.fs.delete_file(parts[1])
            return f"Archivo '{parts[1]}' eliminado." if ok else "Archivo no encontrado."

        elif c == "ps": #ps lista los procesos 
            procs = self.pm.list_processes()
            return "\n".join([f"PID {pid}: {name} (alive={alive})" for pid, name, alive in procs]) or "No hay procesos."
        elif c == "run" and len(parts) > 1: # run u¿inicia un proceso
            name = parts[1]
            runtime = int(parts[2]) if len(parts) > 2 and parts[2].isdigit() else 8
            pid = self.pm.create_process(name, runtime)
            return f"Proceso '{name}' lanzado con PID {pid}."
        elif c == "kill" and len(parts) > 1: #kill termina un proceso
            pid = int(parts[1])
            ok = self.pm.kill_process(pid)
            return f"Kill enviado a PID {pid}." if ok else "PID no encontrado."
        elif c == "help": #help muestra los comandos disponibles
            return "Comandos: ls, cat <f>, echo <f> <t>, run <n> [s], ps, kill <pid>, exit"
        else:
            return f"Comando no reconocido: {cmd}"
        
# interpreta comandos y conecta los sistemas de archivos y gestor de procesos