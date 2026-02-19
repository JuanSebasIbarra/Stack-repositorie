from tower import Tower


class HanoiGame:
    """Controla la lógica del juego."""

    def __init__(self, num_disks: int) -> None:
        self.source = Tower("A")
        self.auxiliary = Tower("B")
        self.destination = Tower("C")
        self.num_disks = num_disks

        # Inicializar discos (el mayor abajo)
        for disk in range(num_disks, 0, -1):
            self.source.add_disk(disk)

    def display_status(self) -> None:
        """Muestra el estado actual de todas las torres."""
        print(f"\nEstado: {self.source} | {self.auxiliary} | {self.destination}")

    def solve(self) -> None:
        """Resuelve el juego recursivamente."""
        print(f"\n=== Resolviendo Torres de Hanoi con {self.num_disks} discos ===")
        self.display_status()
        self._move_disks(
            len(self.source._stack._items),
            self.source,
            self.destination,
            self.auxiliary,
        )
        print(f"\n=== ¡Juego completado! ===")
        self.display_status()

    def _move_disks(
        self,
        n: int,
        source: Tower,
        destination: Tower,
        auxiliary: Tower,
    ) -> None:
        if n == 1:
            source.move_top_to(destination)
            self.display_status()
        else:
            self._move_disks(n - 1, source, auxiliary, destination)
            source.move_top_to(destination)
            self.display_status()
            self._move_disks(n - 1, auxiliary, destination, source)
