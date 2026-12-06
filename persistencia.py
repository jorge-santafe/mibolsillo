import json

ruta = "C:\\Users\\Estudiante.CX102411587\\Desktop\\mibolsillo\\"
archivo = "gastos.json"


def cargar_datos():
    with open(ruta + archivo, "r", encoding="utf-8") as arch:
        return json.load(arch)


def guardar_datos(informacion):
    with open(ruta + archivo, "w", encoding="utf-8") as arch:
        json.dump(informacion, arch, indent=4, ensure_ascii=False)