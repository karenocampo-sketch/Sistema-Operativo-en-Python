# shell.py -- intérprete de comandos del "OS"

class Shell:
    def __init__(self, fs, pm):
        self.fs = fs
        self.pm = pm

    def run(self):
        while True:
            cmd = input("mi-os> ").strip().split()
            if not cmd:
                continue

            if cmd[0] == "exit":
                print("Apagando el sistema...")
                break
            elif cmd[0] == "ls":
                print("Archivos:", ", ".join(self.fs.list_files()))
            elif cmd[0] == "cat" and len(cmd) > 1:
                print(self.fs.read_file(cmd[1]))
            elif cmd[0] == "echo" and len(cmd) > 2:
                filename, text = cmd[1], " ".join(cmd[2:])
                print(self.fs.write_file(filename, text))
            elif cmd[0] == "ps":
                procesos = self.pm.list_processes()
                for pid, name in procesos:
                    print(f"{pid}: {name}")
            elif cmd[0] == "run" and len(cmd) > 1:
                pid = self.pm.create_process(cmd[1])
                print(f"Proceso '{cmd[1]}' iniciado con PID {pid}")
            else:
                print("Comando no reconocido.")
