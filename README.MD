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
- `git init`: Se utiliza para inicializar el repositorio de git.
- `git add`: Se utilizo para agregar los archivos al staging area.
- `git commit -m`: Se utilizo para confirmar los cambios a guardar. En este caso el primer commit del repositorio fue el .gitignore

    ![uso de git add y git commit de manera gráfica](images/git-commit.webp)
- `git clone`: se utilizo para clonar el respositorio remoto de manera local.

    ![uso del comando git clone](images/git-clone.webp)
- `git remote -v`: se utiliza para verificar que el repositorio local esta conectado al repositorio remoto.
- `git pull origin main`: se utiliza para traer los cambios del repositorio remoto al repositorio local.

    ![uso de git remote y git pull](images/git-pull.webp)
- `git branch <nombre_de_la_rama>` o `git branch -c <nombre_de_la_rama>`: se utiliza para crear una rama.
- `git branch`: lista todas las ramas del repositorio y marca con un `*` la rama actual.
- `git switch <nombre_de_la_rama>` o `git checkout <nombre_de_la_rama>`: se utiliza para cambiar a una rama existente.

    ![uso de git branch y git switch](images/git-branch-git-switch.webp)
- `git merge`: se utiliza para fusionar una rama con otra.

    ![uso de git merge](images/git-merge.png)
- `git revert`: se utilizo para deshacer los cambios de un commit y creando uno nuevo commit con los cambios correspondientes.

    ![uso de git revert](/images/git-revert-command.png)
    ![uso de git revert](images/git-revert.png)
    ![uso de git revert](images/git-revert-graph.png)
- `git push`: se utilizo para subir los cambios del repositorio local al repositorio remoto.

    ![uso de git push](/images/git-push.webp)

# Flujo de trabajo entre Git y GitHub
![uso de git push](/images/flujo-de-trabajo.png)