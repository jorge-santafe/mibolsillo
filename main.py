from registrar_gasto import registrar_gasto
from listar_gastos import listar_gastos
from ver_total import ver_total


def main():
    while True:
        print("=" * 45)
        print("   MIBOLSILLO - FONDO DE EMPLEADOS UNIDOS")
        print("=" * 45)
        print("1. Registrar gasto")
        print("2. Listar gastos")
        print("3. Ver total gastado")
        print("4. Salir")
        print("=" * 45)

        opcion = input("Seleccione una opción: ").strip()
        match opcion:
            case "1":
                registrar_gasto()

            case "2":
                listar_gastos()

            case "3":
                print(f"Total gastado: ${ver_total():,}")

            case "4":
                print("Gracias por utilizar Mi Bolsillo.")
                break

            case _:
                print("Opción inválida.")


main()
