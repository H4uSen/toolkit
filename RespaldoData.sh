#!/bin/bash
#Variable Globales
USER="developer"
PASS="Developer+2025"
HOST="localhost"
DATABASE="calific"
PATH_DB="/home/cubillax/DATADB"
DATE=$(date +'%Y-%m-%d_%H-%M-%S')

#Crear carpeta
BACKUPS_FILE="$PATH_DB/$DATABASE-$DATE.sql"

# Ejecutar Backups

mysqldump -u $USER -p$PASS -h $HOST  $DATABASE > $BACKUPS_FILE

if [ $? -eq 0 ]
               then
                    echo "Respaldo generado de form exitosa"
else
    echo "Error en el proceso de ejecutar backups en la DB $DATABASE"

fi
echo "repaldo Ejecutado con exito"
