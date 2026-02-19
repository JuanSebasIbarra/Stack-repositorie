from stack import Stack


class Tower:
 

    def __init__(self, name: str) -> None:
        self.name = name
        self._stack = Stack()

    def add_disk(self, disk: int) -> None:
        """Agrega un disco respetando las reglas."""
        if not self._stack.is_empty() and self._stack.top() < disk:
            raise ValueError(
                f"No se puede colocar el disco {disk} sobre uno más pequeño."
            )
        self._stack.push(disk)

    def move_top_to(self, destination: "Tower") -> None:
        """Mueve el disco superior a otra torre."""
        disk = self._stack.pop()
        disk_size = disk
        destination.add_disk(disk)
        print(f"Movimiento: Disco de tamaño {disk_size} de {self.name} -> {destination.name}")

    def is_empty(self) -> bool:
        return self._stack.is_empty()

    def __repr__(self) -> str:
        return f"{self.name}: {self._stack}"
