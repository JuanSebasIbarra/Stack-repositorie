from game import HanoiGame
from tower import Tower


class InteractiveHanoiGame:
    """Versión interactiva del juego de Hanoi."""

    def __init__(self, num_disks: int) -> None:
        self.game = HanoiGame(num_disks)
        self.towers = {
            "A": self.game.source,
            "B": self.game.auxiliary,
            "C": self.game.destination,
        }
        self.move_count = 0

    def display_board(self) -> None:
        """Muestra el tablero actual de forma visual."""
        print("\n" + "=" * 50)
        print(f"Estado del juego - Movimientos: {self.move_count}")
        print("=" * 50)
        for name, tower in self.towers.items():
            print(f"Torre {name}: {tower._stack}")

    def is_won(self) -> bool:
        """Verifica si se ganó el juego."""
        return (
            self.game.destination._stack.is_empty() == False
            and self.game.source._stack.is_empty()
            and self.game.auxiliary._stack.is_empty()
            and len(self.game.destination._stack._items) == self.game.num_disks
        )

    def player_move(self) -> bool:
        """Permite que el jugador haga un movimiento."""
        self.display_board()
        
        while True:
            try:
                move = input("\nIngresa tu movimiento (ej: A->B o escribe 'salir'): ").strip().upper()
                
                if move == "SALIR":
                    return False
                
                if len(move) != 4 or move[1:3] != "->":
                    print("Formato inválido. Usa: A->B")
                    continue
                
                source_name = move[0]
                dest_name = move[3]
                
                if source_name not in self.towers or dest_name not in self.towers:
                    print("Torres inválidas. Usa A, B o C")
                    continue
                
                if source_name == dest_name:
                    print("No puedes mover a la misma torre.")
                    continue
                
                source = self.towers[source_name]
                destination = self.towers[dest_name]
                
                if source.is_empty():
                    print(f"La torre {source_name} está vacía.")
                    continue
                
                source.move_top_to(destination)
                self.move_count += 1
                return True
                
            except ValueError as e:
                print(f"Movimiento inválido: {e}")
            except Exception as e:
                print(f"Error: {e}")

    def play(self) -> None:
        """Inicia el modo de juego interactivo."""
        print(f"\n{'*' * 50}")
        print(f"* TORRES DE HANOI - Modo Interactivo ({self.game.num_disks} discos) *")
        print(f"{'*' * 50}")
        print("\nObjectivo: Mueve todos los discos de la torre A a la torre C")
        print("Reglas: No puedes colocar un disco más grande sobre uno más pequeño")
        print("\nTorres: A (origen), B (auxiliar), C (destino)")
        
        self.display_board()
        
        while True:
            if not self.player_move():
                print("\n¡Juego cancelado!")
                break
            
            if self.is_won():
                self.display_board()
                print(f"\n{'*' * 50}")
                print(f"¡¡¡ ¡GANASTE! !!!") 
                print(f"Completaste el juego en {self.move_count} movimientos")
                print(f"{'*' * 50}")
                break

    def show_solution(self) -> None:
        """Muestra la solución automáticamente."""
        print(f"\n{'*' * 50}")
        print(f"* TORRES DE HANOI - Solución Automática ({self.game.num_disks} discos) *")
        print(f"{'*' * 50}")
        self.game.solve()
