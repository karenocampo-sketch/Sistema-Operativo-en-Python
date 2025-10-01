# process.py -- simulación de procesos

import threading
import time

class SimProcess(threading.Thread):
    def __init__(self, pid, name, console_queue, runtime=10):
        super().__init__(daemon=True)
        self.pid = pid
        self.name = name
        self.console_queue = console_queue
        self._stop_event = threading.Event()
        self.runtime = runtime
# Simula un proceso que imprime mensajes periódicamente
# hereda de threading.Thread para crear un hilo de ejecucion
# pid: identificador del proceso, 
# name: nombre del proceso
# console_queue: cola para enviar mensajes a la consola 

    def run(self):
        start = time.time()
        self.console_queue.put(f"[PID {self.pid}] {self.name} iniciado.")
        counter = 0
        while not self._stop_event.is_set() and (time.time() - start) < self.runtime:
            time.sleep(1)
            counter += 1
            self.console_queue.put(f"[PID {self.pid}] {self.name}: tick {counter}")
        if not self._stop_event.is_set():
            self.console_queue.put(f"[PID {self.pid}] {self.name} finalizado.")
        else:
            self.console_queue.put(f"[PID {self.pid}] {self.name} detenido (kill).")

    def stop(self):
        self._stop_event.set()

class ProcessManager:
    def __init__(self, console_queue):
        self.processes = {}
        self.next_pid = 1
        self.lock = threading.Lock()
        self.console_queue = console_queue

    def create_process(self, name, runtime=10):
        with self.lock:
            pid = self.next_pid
            self.next_pid += 1
            proc = SimProcess(pid, name, self.console_queue, runtime)
            self.processes[pid] = proc
            proc.start()
            return pid

    def list_processes(self):
        with self.lock:
            return [(pid, p.name, p.is_alive()) for pid, p in self.processes.items()]

    def kill_process(self, pid):
        with self.lock:
            p = self.processes.get(pid)
            if p is None:
                return False
            p.stop()
            return True

# simulacion de procesos y gestor de procesos