from interactive import InteractiveHanoiGame


def main() -> None:
    """Menú principal del juego."""
    while True:
        print("\n" + "=" * 50)
        print("TORRES DE HANOI")
        print("=" * 50)
        print("1. Jugar (Modo Interactivo)")
        print("2. Ver Solución (Modo Automático)")
        print("3. Salir")
        print("=" * 50)
        
        choice = input("Elige una opción (1-3): ").strip()
        
        if choice == "1":
            while True:
                try:
                    num_disks = int(input("\n¿Cuántos discos deseas? (1-7 recomendado): "))
                    if num_disks < 1 or num_disks > 10:
                        print("Por favor, ingresa un número entre 1 y 10")
                        continue
                    break
                except ValueError:
                    print("Ingresa un número válido")
            
            game = InteractiveHanoiGame(num_disks)
            game.play()
            
        elif choice == "2":
            while True:
                try:
                    num_disks = int(input("\n¿Cuántos discos deseas? (1-7 recomendado): "))
                    if num_disks < 1 or num_disks > 10:
                        print("Por favor, ingresa un número entre 1 y 10")
                        continue
                    break
                except ValueError:
                    print("Ingresa un número válido")
            
            game = InteractiveHanoiGame(num_disks)
            game.show_solution()
            
        elif choice == "3":
            print("\n¡Hasta luego!")
            break
        else:
            print("Opción inválida. Intenta de nuevo.")


if __name__ == "__main__":
    main()

