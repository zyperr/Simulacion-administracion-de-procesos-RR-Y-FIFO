class Procesos:
    def __init__(self, id_proc, rafagas, tiempo_llegada, tiempo_bloqueo):
        self.id_proc = id_proc
        self.rafagas = list(rafagas)  # Almacenamos las ráfagas
        self.tiempo_llegada = tiempo_llegada
        self.tiempo_bloqueo = tiempo_bloqueo

        self.estado = None
        self.tiempo_bloqueo_restante = 0
        self.indice_rafaga_actual = 0
        # Asignamos la primera ráfaga al tiempo restante
        self.tiempo_restante_rafaga = self.rafagas[self.indice_rafaga_actual]

    def cargar_siguiente_rafaga(self):

        if self.tiene_rafagas_pendientes():
            self.indice_rafaga_actual += 1
            # Asigna la siguiente ráfaga de la lista original
            self.tiempo_restante_rafaga = self.rafagas[self.indice_rafaga_actual]

    def tiene_rafagas_pendientes(self):
        # Comprueba si el índice actual está dentro de los límites de la lista
        return self.indice_rafaga_actual < len(self.rafagas)-1