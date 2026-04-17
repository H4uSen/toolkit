#!/usr/bin/env python3
# Developer: Universidad
from tkinter import *
from tkinter import font
from tkinter import messagebox
from tkinter import scrolledtext
import subprocess
import sys
from pathlib import Path


SCRIPT_PATH = Path(__file__).resolve().parent / "scripts" / "apache_security.sh"
TOOLKIT_PATH = Path(__file__).resolve().parent / "linux_toolkitsSO2.py"


def run_script(action):
    if not SCRIPT_PATH.exists():
        return 1, f"No se encontro script: {SCRIPT_PATH}"

    result = subprocess.run(
        ["bash", str(SCRIPT_PATH), action],
        capture_output=True,
        text=True,
        check=False,
    )
    salida = result.stdout.strip() or result.stderr.strip() or "Sin salida"
    return result.returncode, salida


def Evaluar_check_v():
    print("Aplicando configuracion...")
    ck1 = str(check_v.get())

    if ck1 == "1":
        code, salida = run_script("apply-enable")
        if code == 0:
            messagebox.showinfo("INFO", message="Seguridad Activada")
        else:
            messagebox.showwarning("ERROR", message=salida)
        estado_var.set(salida)

    if ck1 == "0":
        code, salida = run_script("apply-disable")
        if code == 0:
            messagebox.showinfo("INFO", message="Seguridad Desactivada")
        else:
            messagebox.showwarning("ERROR", message=salida)
        estado_var.set(salida)

    VER_CONFIG()


def VER_CONFIG():
    _, salida = run_script("headers")
    area1.delete("1.0", END)
    area1.insert(END, salida)


def abrir_linux_toolkit():
    if not TOOLKIT_PATH.exists():
        messagebox.showwarning("ERROR", message=f"No se encontro: {TOOLKIT_PATH}")
        return

    try:
        subprocess.Popen([sys.executable, str(TOOLKIT_PATH)])
    except Exception as ex:
        messagebox.showwarning("ERROR", message=f"No se pudo abrir Linux Toolkit: {ex}")


# Crear la ventana
v0 = Tk()
v0.title("Seguridad Apache Server")
v0.geometry("800x500+300+200")

# Fuentes
text1 = font.Font(family="Arial", size=25)
text2 = font.Font(family="Helvetica", size=16)

# Variables
check_v = IntVar(value=1)
estado_var = StringVar(value="")

# Zona de Etiquetas
Label(v0, text="Apache Server Security", font=text1).place(x=180, y=10)
Label(v0, text="Activar/Inactivar Ocultar Version Apache", font=text2).place(x=20, y=70)

# Zona de Botones
Checkbutton(
    v0,
    text="Activar Seguridad",
    variable=check_v,
    onvalue=1,
    offvalue=0,
    font=("Helvetica", 14, "bold"),
).place(x=20, y=100)

Button(v0, text="VER_CONFIG", bg="#f5a100", fg="black", width=14, font=("Helvetica", 12, "bold"), command=VER_CONFIG).place(x=20, y=165)
Button(v0, text="APLICAR", bg="black", fg="white", width=14, font=("Helvetica", 12, "bold"), command=Evaluar_check_v).place(x=190, y=165)
Button(v0, text="REALIZAR BACKUP", bg="#2c7be5", fg="white", width=14, font=("Helvetica", 12, "bold"), command=abrir_linux_toolkit).place(x=360, y=165)

Label(v0, textvariable=estado_var, fg="blue").place(x=20, y=210)

area1 = scrolledtext.ScrolledText(v0, width=94, height=14)
area1.place(x=20, y=240)

VER_CONFIG()
v0.mainloop()
