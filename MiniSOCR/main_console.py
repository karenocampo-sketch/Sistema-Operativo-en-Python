# programa principal en modo consola que usa el kernel

from kernel import Kernel # importa la clase kernel

def main():
    k = Kernel()
    print("Mini SOCMKO (consola). Escribe 'help' para ver los  comandos.")
    while True:
        cmd = input("> ") # lee comando de usuario, bucle infinito
        if cmd in ("exit", "shutdown"): # si es exit o shutdown, sale del bucle
            print("Apagando el sistema ...")
            break
        result = k.run_command(cmd) # ejecuta el comando en el kernel
        if result:
            print(result)

if __name__ == "__main__":
    main()