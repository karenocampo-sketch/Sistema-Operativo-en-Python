# filesystem.py -- sistema de archivos

import threading 
# sistema para trabajar con hilos de ejecucion
class FileSystem:
    # definicion de la clase FileSystem, self.files diccionario en memoria que guarda archivos
    def __init__(self):
        self.files = {"readme.txt": "Bienvenido a Mi SO CRKO.\nUsa la consola o la GUI para interactuar."}
        self.lock = threading.Lock()

    def list_files(self):
        with self.lock:
            return list(self.files.keys())

    def read_file(self, filename):
        with self.lock:
            return self.files.get(filename, None)

    def write_file(self, filename, content):
        with self.lock:
            self.files[filename] = content

    def delete_file(self, filename):
        with self.lock:
            if filename in self.files:
                del self.files[filename]
                return True
            return False

# definicion de metodos listas, escritura lectura y borrado de archivos
