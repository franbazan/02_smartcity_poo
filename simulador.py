from vehiculo import Vehiculo


class Flota:
    """Gestiona los vehículos eléctricos de la ciudad."""

    def __init__(self) -> None:
        self._vehiculos: list[Vehiculo] = []

    def agregar_vehiculo(self, vehiculo: Vehiculo) -> None:
        """Añade un vehículo si su matrícula no está registrada."""

        for v in self._vehiculos:
            if v.matricula == vehiculo.matricula:
                raise ValueError(
                    f"Ya existe un vehículo con matrícula {vehiculo.matricula}"
                )

        self._vehiculos.append(vehiculo)

    def simular_jornada(self, distancia_km: float) -> dict:
        """Simula un trayecto para todos los vehículos."""

        total_ok = 0
        total_fallos = 0

        for v in self._vehiculos:
            resultado = v.conducir(distancia_km)

            if resultado:
                total_ok += 1
            else:
                total_fallos += 1

        return {
            "exitosos": total_ok,
            "fallidos": total_fallos
        }

    def recargar_flota_critica(
        self,
        umbral_bateria: float = 20.0,
        kwh_carga: float = 15.0
    ) -> int:
        """Recarga los vehículos con batería igual o inferior al umbral."""

        recargados = 0

        for v in self._vehiculos:
            if v.nivel_bateria <= umbral_bateria:
                v.recargar(kwh_carga)
                recargados += 1

        return recargados
