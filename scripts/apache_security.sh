#!/usr/bin/env bash
set -u

find_apache_ctl() {
  local candidate
  for candidate in apachectl apache2ctl httpd; do
    if command -v "$candidate" >/dev/null 2>&1; then
      command -v "$candidate"
      return 0
    fi
  done
  return 1
}

set_masking() {
  local mode="$1"
  local security_file="/etc/apache2/apache2.conf"
  local tokens_line
  local signature_line

  if [ ! -f "$security_file" ]; then
    echo "No se encontro $security_file."
    return 1
  fi

  if [ "$mode" = "enable" ]; then
    tokens_line="ServerTokens Prod"
    signature_line="ServerSignature Off"
  else
    tokens_line="ServerTokens Full"
    signature_line="ServerSignature On"
  fi

  if ! cp -f "$security_file" "${security_file}.bak" 2>/dev/null; then
    echo "Sin permisos para respaldar/escribir $security_file. Ejecuta con sudo."
    return 1
  fi

  if grep -qiE '^[[:space:]]*ServerTokens\b' "$security_file"; then
    sed -i -E '/^[[:space:]]*ServerTokens\b/Id' "$security_file" || {
      echo "Sin permisos para escribir $security_file. Ejecuta con sudo."
      return 1
    }
  fi
  echo "$tokens_line" >>"$security_file" || {
    echo "Sin permisos para escribir $security_file. Ejecuta con sudo."
    return 1
  }

  if grep -qiE '^[[:space:]]*ServerSignature\b' "$security_file"; then
    sed -i -E '/^[[:space:]]*ServerSignature\b/Id' "$security_file" || {
      echo "Sin permisos para escribir $security_file. Ejecuta con sudo."
      return 1
    }
  fi
  echo "$signature_line" >>"$security_file" || {
    echo "Sin permisos para escribir $security_file. Ejecuta con sudo."
    return 1
  }

  echo "Configuracion actualizada: $security_file (backup: ${security_file}.bak)"
  return 0
}

apache_reload() {
  local apachectl

  if ! apachectl="$(find_apache_ctl)"; then
    echo "No se encontro apachectl/apache2ctl/httpd en PATH."
    return 1
  fi

  local test_output
  if ! test_output="$($apachectl -t 2>&1)"; then
    echo "Configuracion invalida: $test_output"
    return 1
  fi

  if command -v systemctl >/dev/null 2>&1; then
    if systemctl reload apache2 >/dev/null 2>&1 || systemctl reload httpd >/dev/null 2>&1; then
      echo "Apache recargado con exito."
      return 0
    fi
  fi

  local graceful_output
  if graceful_output="$($apachectl -k graceful 2>&1)"; then
    echo "Apache recargado con apachectl -k graceful."
    return 0
  fi

  echo "No se pudo recargar Apache: $graceful_output"
  return 1
}

fetch_headers() {
  if command -v curl >/dev/null 2>&1; then
    if curl -I http://localhost 2>/dev/null; then
      return 0
    fi
  fi

  if command -v wget >/dev/null 2>&1; then
    wget -S --spider http://localhost 2>&1
    return 0
  fi

  echo "Instala curl o wget para consultar headers HTTP."
  return 1
}

case "${1:-}" in
  enable)
    set_masking "enable"
    ;;
  disable)
    set_masking "disable"
    ;;
  reload)
    apache_reload
    ;;
  headers)
    fetch_headers
    ;;
  apply-enable)
    set_masking "enable" || exit 1
    apache_reload
    ;;
  apply-disable)
    set_masking "disable" || exit 1
    apache_reload
    ;;
  *)
    echo "Uso: $0 {enable|disable|reload|headers|apply-enable|apply-disable}"
    exit 2
    ;;
esac
