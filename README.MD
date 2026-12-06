# MI BOLSILLO
## Descripción 
Es una aplicación de consola desarrollada en Python que permite registrar, consultar y calcular el total de gastos personales. La información se almacena en un archivo JSON, lo que permite conservar los registros despues de cerrar el programa.

## Funcionalidades
- Registrar gastos por categoría, descripción y valor.
- Listar los gastos almacenados.
- Calcular el total de dinero gastado.
- Validar que el valor del gasto no sea un número entero mayor que cero.
- Almacenar y recuperar información mediante un archivo JSON.

## Integrantes del proyecto y distribución de responsabilidades
### Jorge Andrés Santafe Guerrero (Estudiante A)
Módulos y archivos asignados
```text
    ├── main.py
    ├── registrar_gasto.py
    ├── .gitignore
    └── README.md
```
### Deinner Duvan Infante Olarte (Estudiante B)
Módulos y archivos asignados
```text
    ├── gastos.json
    ├── persistencia.py
    ├── ver_total.py
    └── persitencia.py
```
## Comandos de Git utilizados
- `git init`: Se utiliza para inicializar el repositorio de git
- `git add`: Se utilizo para agregar los archivos al staging area
- `git commit -m`: Se utilizo para confirmar los cambios a guardar. En este caso el primer commit del repositorio fue el .gitignore
