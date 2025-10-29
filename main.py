from xmlrpc.client import MAXINT

from tabulate import tabulate
from Planificador import PlanificadorRR
from Procesos import Procesos
from colorama import init,Fore,Style
init(autoreset=True)

# --- Setup de tu código ---
so_tiempo_restante = 0
clock = 0
proceso_actual: Procesos = None
tiempo_quantum_restante = 0
accion_so_actual = None
opciones:int = -1
cola_listos = []
cola_bloqueados = []
tiempo_bloqueo = 0
rr = PlanificadorRR(0, True, False, 10)
politica:str = "f"




# Todo - Profe le agregamos FIFO
# TODO - Integrantes - Vera Muaricio - Vera Maximiliano

while opciones != 0:
    print("1. Agregar Proceso")
    print("0. Iniciar Simulacion")
    opciones = int(input("Seleccione una opción: "))
    cant_a_agregar = 0
    cant_rafagas = 0
    match opciones:
        case 1:
            bloqueo = 0
            rafaga = 0
            rafagas = []
            t_llegada = 0
            i=1
            c = 1
            while True:
                try:
                    bloqueo = int(input("Ingrese el tiempo de bloqueo (múltiplo de 10): "))

                    if bloqueo % 10 == 0 and bloqueo >= 10:
                        break
                    else:
                        print("Error: El número debe ser un múltiplo de 10.")

                except ValueError:
                    print("Error: Debe ingresar un número.")
            tiempo_bloqueo = bloqueo
            while True:
                cant_a_agregar = int(input("Ingrese la cantidad de procesos a agregar: "))
                if cant_a_agregar > 0:
                    break
                else:
                    print("Error: Debe ingresar un número mayor a 0.")
            while cant_a_agregar > 0:

                rafagas = []
                c = 1


                cant_rafagas = int(input(f"\nP{i} - cantidad de rafagas: "))

                if cant_rafagas > 0:

                    # --- Bucle para ráfagas ---
                    while cant_rafagas > 0:
                        rafaga = int(input(f"  P{i} - Ingrese la rafaga {c}: "))
                        if rafaga % 10 == 0 and rafaga >= 10:
                            cant_rafagas = cant_rafagas - 1
                            rafagas.append(rafaga)
                            c += 1
                        else:
                            print("  Error: El número debe ser un múltiplo de 10.")


                    while True:
                        t_llegada = int(input(f"P{i} - Tiempo de llegada: "))


                        if t_llegada % 10 == 0 and t_llegada >= 0:
                            break
                        else:
                            print("  Error: El número debe ser 0 o un múltiplo de 10.")


                    rr.agregarProceso(Procesos(f"P{i}", rafagas, t_llegada, tiempo_bloqueo))
                    i += 1
                    cant_a_agregar -= 1

                else:
                    print("Error: Debe ingresar un número mayor a 0.")
        case 0:
            while True:
                if len(rr.p) == 0:
                    opciones = -1
                    print("\n Porfavor agregue procesos\n")
                    break
                print("Round Robin (R)")
                print("FIFO (F)")
                while True:
                    politica = input("Seleccione una politica: ").lower().strip()[0]
                    if politica.startswith("r") or politica.startswith("f"):
                        break
                    else:
                        print("Error: Debe ingresar 'r' o 'f'.")

                match politica:
                    case 'r':
                        while True:
                            quantum = int(input("Ingrese el quantum (múltiplo de 10): "))

                            if quantum % 10 == 0 and quantum >= 10:
                                rr.quantum = quantum
                                break
                            else:
                                print("Error: El número debe ser un múltiplo de 10.")
                        break
                    case 'f':
                        rr.quantum = MAXINT
                        break
                    case _:
                        print("Opción inválida")
        case _:
            if opciones != -1:
                print("Opción inválida")

tabla = [["Bloqueo"], ["Ejecucion"], ["Listo"], ["S.O"], ["Tiempo"]]

init_cont = 0
total_entradas = 0
cant_bloqueados = []
tiempos_llegada = []

for i in rr.p:
    tiempos_llegada.append(i.tiempo_llegada)
    for j in i.rafagas:
        total_entradas += j
for i in rr.p:
    for j in i.rafagas:
        cant_bloqueados.append((len(i.rafagas)-1)*tiempo_bloqueo)
        break

print(max(tiempos_llegada))
tiempo_estimado = total_entradas + sum(cant_bloqueados) + max(tiempos_llegada)
TIEMPO_MAXIMO_SIMULACION = tiempo_estimado + (100*len(rr.p))


def init_tabla():
    global init_cont
    tabla[0].append("")
    tabla[1].append("")
    tabla[2].append("")
    tabla[3].append("")
    tabla[4].append(str(init_cont))


while init_cont < TIEMPO_MAXIMO_SIMULACION:
    init_tabla()
    init_cont += 10


proceso_para_bloquear = None
accion_so_bloqueo = ""
proceso_para_desalojar = None
accion_so_desalojo = ""
cola_llegando = []
proceso_finaliza = []
proceso_terminado_este_ciclo = False
contador = 0



while clock < TIEMPO_MAXIMO_SIMULACION:

    clc_index = (clock // 10) + 1
    if clc_index >= len(tabla[0]):

        break


    if proceso_actual is not None:
        tabla[1][clc_index] = Fore.MAGENTA+f"{proceso_actual.id_proc}" + Style.RESET_ALL

    str_listos_actual = ""
    for p_listo in cola_listos:
            str_listos_actual += Fore.YELLOW+ p_listo.id_proc + " " + Style.RESET_ALL
    tabla[2][clc_index] = str_listos_actual.strip()

    str_bloq_actual = ""
    for p_bloq in cola_bloqueados:
        str_bloq_actual += Fore.LIGHTRED_EX+p_bloq.id_proc + " " + Style.RESET_ALL
    tabla[0][clc_index] = str_bloq_actual.strip()



    so_accion_del_ciclo = ""
    proceso_recien_bloqueado = None

    proceso_llegando = None
    for p in rr.p:
        if p.tiempo_llegada == clock and p.estado is None:


            if proceso_actual is not None:

                p.tiempo_llegada += 10  #


            elif accion_so_bloqueo != "" or accion_so_desalojo != "":

                p.tiempo_llegada += 10


            else:

                if proceso_llegando is None:
                    proceso_llegando = p
                else:

                    p.tiempo_llegada += 10

    if proceso_llegando is not None:
        proceso_llegando.estado = "listo"
        if proceso_llegando not in cola_listos:
            cola_listos.append(proceso_llegando)
        so_accion_del_ciclo = f"1{proceso_llegando.id_proc}"
        rr.so = True


    elif accion_so_bloqueo != "":
        so_accion_del_ciclo = accion_so_bloqueo


        if so_accion_del_ciclo.startswith("6"):
            proceso_finaliza.append((proceso_para_bloquear.id_proc,clock))
            contador+=1
            proceso_para_bloquear.estado = "terminado"
            proceso_terminado_este_ciclo = True




        elif so_accion_del_ciclo.startswith("3"):

            proceso_para_bloquear.estado = "bloqueado"
            proceso_para_bloquear.tiempo_bloqueo_restante = proceso_para_bloquear.tiempo_bloqueo

            cola_bloqueados.append(proceso_para_bloquear)
            proceso_recien_bloqueado = proceso_para_bloquear
            proceso_para_bloquear.cargar_siguiente_rafaga()


        proceso_para_bloquear = None
        accion_so_bloqueo = ""


    elif accion_so_desalojo != "":
        so_accion_del_ciclo = accion_so_desalojo
        proceso_para_desalojar.estado = "listo"


        cola_listos.append(proceso_para_desalojar)

        proceso_para_desalojar = None
        accion_so_desalojo = ""


    elif proceso_actual is None:


        proceso_que_termina_io = None
        for p in cola_bloqueados:
            if p.tiempo_bloqueo_restante <= 0:
                proceso_que_termina_io = p
                break

        if proceso_que_termina_io is not None:
            so_accion_del_ciclo = f"4{proceso_que_termina_io.id_proc}"
            cola_bloqueados.remove(proceso_que_termina_io)
            proceso_que_termina_io.estado = "listo"
            cola_listos.append(proceso_que_termina_io)


        elif len(cola_listos) > 0:
            proceso_actual = cola_listos.pop(0)
            proceso_actual.estado = "ejecutando"
            tiempo_quantum_restante = rr.quantum
            so_accion_del_ciclo = f"2{proceso_actual.id_proc}"


    elif proceso_actual is not None:
        tiempo_quantum_restante -= 10
        proceso_actual.tiempo_restante_rafaga -= 10
        rr.cpu = False
        if proceso_actual.tiempo_restante_rafaga <= 0:
            if so_accion_del_ciclo == "":





                if not proceso_actual.tiene_rafagas_pendientes():

                    accion_so_bloqueo = f"6{proceso_actual.id_proc}"
                else:

                    accion_so_bloqueo = f"3{proceso_actual.id_proc}"

                proceso_para_bloquear = proceso_actual
                proceso_actual = None
                rr.cpu = True
        elif tiempo_quantum_restante <= 0:

            proceso_actual.estado = "listo"
            # cola_listos.append(proceso_actual) <--- eliminar linea

            accion_so_desalojo = f"5{proceso_actual.id_proc}"
            proceso_para_desalojar = proceso_actual
            proceso_actual = None
            rr.cpu = True

    else:
        rr.cpu = False




    for p in cola_bloqueados:

        if p is not proceso_recien_bloqueado:
            p.tiempo_bloqueo_restante -= 10


    if so_accion_del_ciclo != "":
        tabla[3][clc_index] = Fore.BLUE + so_accion_del_ciclo + Style.RESET_ALL

    if proceso_terminado_este_ciclo:
        tabla[4][clc_index] = Fore.GREEN + tabla[4][clc_index]+ Style.RESET_ALL
        proceso_terminado_este_ciclo = False

    clock += 10

# --- FIN DEL BUCLE ---
if politica == "r":
    print(Fore.LIGHTBLUE_EX + "Simulacion Realizada - Round Robin" + Style.RESET_ALL)
else:
    print(Fore.LIGHTBLUE_EX + "Simulacion Realizada - FIFO" + Style.RESET_ALL)

print(tabulate(tabla, headers="firstrow", tablefmt="grid"))

print(Fore.MAGENTA+"Tabla de procesos Terminados" + Style.RESET_ALL)
print(tabulate(proceso_finaliza, headers="firstrow", tablefmt="grid"))