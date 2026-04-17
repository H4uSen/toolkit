#!/usr/bin/env bash
set -u

if [ "$#" -ne 3 ]; then
  echo "Uso: $0 <device> <mount_point> <source_dir>"
  exit 2
fi

DEVICE="$1"
MOUNT_POINT="$2"
SOURCE_DIR="$3"
DATE_TAG="$(date +%F)"
DEST_DIR="$MOUNT_POINT/$DATE_TAG"

if [ ! -d "$SOURCE_DIR" ]; then
  echo "No existe el directorio origen: $SOURCE_DIR"
  exit 1
fi

for cmd in mount umount rsync chattr sudo; do
  if ! command -v "$cmd" >/dev/null 2>&1; then
    echo "Comando no encontrado: $cmd"
    exit 1
  fi
done

if ! sudo -n true >/dev/null 2>&1; then
  echo "Se requieren privilegios sudo sin prompt (NOPASSWD) para ejecutar este backup desde GUI."
  exit 1
fi

sudo mkdir -p "$MOUNT_POINT" || {
  echo "No se pudo crear el punto de montaje: $MOUNT_POINT"
  exit 1
}

sudo mount "$DEVICE" "$MOUNT_POINT" || {
  echo "No se pudo montar $DEVICE en $MOUNT_POINT"
  exit 1
}

cleanup() {
  sudo umount "$MOUNT_POINT" >/dev/null 2>&1 || true
}
trap cleanup EXIT

sudo mkdir -p "$DEST_DIR" || {
  echo "No se pudo crear destino: $DEST_DIR"
  exit 1
}

sudo rsync -a "$SOURCE_DIR"/ "$DEST_DIR"/ || {
  echo "Error ejecutando rsync"
  exit 1
}

if ! sudo chattr -R +i "$DEST_DIR"; then
  echo "Backup copiado, pero no se pudo aplicar chattr +i en $DEST_DIR"
  exit 1
fi

echo "Backup en disco completado: $DEST_DIR"
exit 0
