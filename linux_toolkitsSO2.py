# Developer: Universidad
from tkinter import *
from tkinter import ttk
from tkinter import font
from tkinter import messagebox
from tkinter import simpledialog
import subprocess
import os
import time
from pathlib import Path
from tkinter import scrolledtext


BASE_DIR = Path(__file__).resolve().parent
HOME_DIR = Path.home()
BACKUP_SCRIPT = BASE_DIR / "RespaldoData.sh"
BACKUP_DIR = HOME_DIR / "DATADB"
AT_SCRIPT = HOME_DIR / "script_at.sh"
DISK_BACKUP_SCRIPT = BASE_DIR / "scripts" / "backup_disk.sh"

# crear ventana
v0=Tk()
v0.title("HERRAMIENTAS DE BACKUP")
v0.geometry("800x600+300+200")

#Zona de Funciones

def clean():
             horai.set('')
             minini.set('')
             horaf.set('')
             minf.set('')

def save_cron():
                print("Configurando Horario....")
                hi=str(horai.get())
                mi=str(minini.get())
                hf=str(horaf.get())
                mf=str(minf.get())
                dia="*"
                mes="*"
                its="*"
                tab=" "
                user="root"
                path1=str(BACKUP_SCRIPT)

                os.system("sudo chmod -R 777 /etc/cron.d/task1")
                
                cadena1=(str(mi)+''+str(tab)+''+str(hi)+''+str(tab)+''+str(dia)+''+str(tab)+''+str(mes)+''+str(tab)+''+str(its)+''+str(tab)+''+str(user)+''+str(tab)+''+str(path1))
                time.sleep(1)
                try:
                             pf=open("/etc/cron.d/task1","w")
                             pf.write(cadena1)
                             pf.write("\n")
                             pf.close()
                except PermissionError:
                             messagebox.showwarning("ERROR", message="Sin permisos para escribir /etc/cron.d/task1")
                             return

                time.sleep(0.1)

                # Revertir permiso
                os.system("sudo chmod -R 755 /etc/cron.d/task1")
                time.sleep(0.1)
                                               
                messagebox.showinfo("INFO",message="Tiempo Registrado!!!")
                clean()
                

def save_at():
              a=str(at.get())
              enc="#!/bin/bash"
              comando=f"echo {BACKUP_SCRIPT} | at "
              cadena_at=(str(comando)+''+str(a))
              pf_at=open(AT_SCRIPT,"w")
              pf_at.write(enc)
              pf_at.write("\n")
              pf_at.write(cadena_at)
              pf_at.write("\n")
              pf_at.close()

              time.sleep(0.1)

              os.system(f"bash {AT_SCRIPT} &")
              messagebox.showinfo("INFO",message="Tiempo AT Programado")
                                
            
                                    

def cron():
           v1=Toplevel()
           v1.title("Toolkits")
           v1.geometry("400x400+300+200")
           v1.config(bg="black")

           text5=font.Font(family="Arial",size=14)
           text6=font.Font(family="Arial",size=16)
           label_hi=Label(v1,text="Hora Inicial: ",font=text5).place(x=10,y=10)
           label_mi=Label(v1,text="Minuto Inicial: ",font=text5).place(x=10,y=40)
           label_hf=Label(v1,text="Hora Final: ",font=text5).place(x=10,y=80)
           label_mf=Label(v1,text="Minuto Final: ",font=text5).place(x=10,y=120)
           label_at=Label(v1,text="TIEMPO AT : ",font=text6).place(x=10,y=190)

           # variables globales
           global horai,minini,horaf,minf,at
           horai=StringVar()
           minini=StringVar()
           horaf=StringVar()
           minf=StringVar()
           at=StringVar()

           txt_horai=Entry(v1,textvariable=horai,width=10,fg="red").place(x=170,y=10)
           txt_minini=Entry(v1,textvariable=minini,width=10,fg="red").place(x=170,y=40)
           txt_horaf=Entry(v1,textvariable=horaf,width=10,fg="red").place(x=170,y=80)
           txt_minf=Entry(v1,textvariable=minf,width=10,fg="red").place(x=170,y=120)
           txt_at=Entry(v1,textvariable=at,width=10,fg="blue").place(x=170,y=190)
           

           btn_savecron=Button(v1,text="Save",fg="white",bg="red",font=("Helvetica",15,"bold"),command=save_cron)
           btn_savecron.place(x=170,y=150)
           btn_saveat=Button(v1,text="SaveAT",fg="white",bg="red",font=("Helvetica",15,"bold"),command=save_at)
           btn_saveat.place(x=170,y=220)
           

           v1.mainloop()


def crear_bk():
               print("Creando Backup...")
               if not BACKUP_SCRIPT.exists():
                              messagebox.showwarning("ERROR", message=f"No existe el script: {BACKUP_SCRIPT}")
                              return
               result = subprocess.run(
                              ["bash", str(BACKUP_SCRIPT)],
                              capture_output=True,
                              text=True,
                              check=False,
               )

               salida = (result.stdout or "") + (result.stderr or "")
               if result.returncode == 0:
                              messagebox.showinfo("INFO", message="Backup creado con Exito")
               else:
                              messagebox.showwarning("ERROR", message=salida.strip() or "Error al crear backup")
               

def listar_bk():
                print("Listar Backups...")
                BACKUP_DIR.mkdir(parents=True, exist_ok=True)
                listado = BACKUP_DIR / "listadoDB.txt"
                os.system(f"ls -l {BACKUP_DIR} > {listado}")
                valor2=subprocess.check_output(f"cat {listado}",shell=True)
                area2=scrolledtext.ScrolledText(v0,width=80,height=10)
                area2.place(x=10,y=200)
                area2.insert(END,valor2)


def crear_bk_disco():
               print("Creando Backup en Disco...")

               if not DISK_BACKUP_SCRIPT.exists():
                              messagebox.showwarning("ERROR", message=f"No existe el script: {DISK_BACKUP_SCRIPT}")
                              return

               device = simpledialog.askstring("Backup Disco", "Dispositivo (ej: /dev/sdb1):", parent=v0)
               if not device:
                              return

               mount_point = simpledialog.askstring("Backup Disco", "Punto de montaje (ej: /backup):", initialvalue="/backup", parent=v0)
               if not mount_point:
                              return

               source_dir = simpledialog.askstring("Backup Disco", "Directorio origen (ej: /datos):", initialvalue=str(BACKUP_DIR), parent=v0)
               if not source_dir:
                              return

               result = subprocess.run(
                              ["bash", str(DISK_BACKUP_SCRIPT), device, mount_point, source_dir],
                              capture_output=True,
                              text=True,
                              check=False,
               )

               salida = (result.stdout or "") + (result.stderr or "")
               if result.returncode == 0:
                              messagebox.showinfo("INFO", message="Backup en disco completado")
               else:
                              messagebox.showwarning("ERROR", message=salida.strip() or "Error al ejecutar backup de disco")
            
# fuentes
text1=font.Font(family="Arial",size=25)
text2=font.Font(family="Helvetica",size=14)
# Zona de Etiquetas
label_t=Label(v0,text="Linux ToolKits System SO2",font=text1).place(x=150,y=5)

# Zona de Botones
btn_cron=Button(v0,text="Servicio_Cron",bg="black",fg="white",width=12,height=1,font=("arial","18","bold"),command=cron)
btn_cron.place(x=10,y=50)
btn_bk=Button(v0,text="Crear BK",bg="black",fg="white",font=("Arial",18,"bold"),command=crear_bk).place(x=210,y=50)
btn_ls=Button(v0,text="Listar BK",bg="black",fg="white",font=("Arial",18,"bold"),command=listar_bk).place(x=360,y=50)     
btn_bkd=Button(v0,text="BK Disco",bg="#1f7a1f",fg="white",font=("Arial",18,"bold"),command=crear_bk_disco).place(x=510,y=50)



v0.mainloop()

