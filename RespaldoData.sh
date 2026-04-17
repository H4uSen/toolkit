#!/bin/bash
#Variable Globales
USER="developer"
PASS="Developer+2025"
HOST="localhost"
DATABASE="calific"
PATH_DB="$HOME/DATADB"
DATE=$(date +'%Y-%m-%d_%H-%M-%S')

#Crear carpeta
mkdir -p "$PATH_DB"
BACKUPS_FILE="$PATH_DB/$DATABASE-$DATE.sql"

# Ejecutar Backups

mysqldump -u $USER -p$PASS -h $HOST  $DATABASE > $BACKUPS_FILE

if [ $? -eq 0 ]
               then
                    echo "Respaldo generado de form exitosa"
                    echo "Respaldo ejecutado con exito"
                    exit 0
else
    echo "Error en el proceso de ejecutar backups en la DB $DATABASE"
    exit 1

fi
