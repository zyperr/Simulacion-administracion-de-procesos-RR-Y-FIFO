class PlanificadorRR:
    def __init__(self, quantum, preemptivo, otro_bool, t_cs):
        self.quantum = quantum
        self.preemptivo = preemptivo
        self.t_cs = t_cs
        self.so = False
        self.cpu = False  # Tu código usa rr.cpu
        self.p = []  # Lista de procesos

    def agregarProceso(self, proceso):
        self.p.append(proceso)
