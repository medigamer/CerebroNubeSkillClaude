#!/usr/bin/env bash
# Verifica desde afuera lo que realmente sirve una tienda de Impultienda.
# Uso: bash verificar-tienda.sh <slug> [pixel_esperado] [url_landing]
# No necesita sesión: solo curl al storefront público (y a la landing si se pasa).
set -u
slug="${1:?slug de la tienda, ej: mi-ebook}"
pixel="${2:-}"
landing="${3:-}"
base="https://${slug}.impultienda.ar"

echo "== ${base}"
code=$(curl -s -o /tmp/_impul_root.html -w '%{http_code}' "$base/")
echo "raíz: HTTP $code"
code=$(curl -s -o /dev/null -w '%{http_code}' -L "$base/checkout")
echo "/checkout: HTTP $code"

ids=$(grep -o 'pixelIds = \[[^]]*\]' /tmp/_impul_root.html | head -1)
echo "píxeles que sirve el storefront: ${ids:-NINGUNO}"
if [ -n "$pixel" ]; then
  if grep -q "$pixel" /tmp/_impul_root.html; then echo "✅ píxel $pixel presente en la tienda"; else echo "❌ píxel $pixel NO está en la tienda"; fi
fi

if [ -n "$landing" ]; then
  echo "== landing: $landing"
  curl -s -L "$landing" -o /tmp/_impul_landing.html
  all=$(grep -oE '[0-9]{15,16}' /tmp/_impul_landing.html | sort -u | tr '\n' ' ')
  echo "IDs de 15-16 dígitos en la landing: ${all:-ninguno}"
  if [ -n "$pixel" ]; then
    if grep -q "$pixel" /tmp/_impul_landing.html; then echo "✅ píxel $pixel presente en la landing"; else echo "❌ píxel $pixel NO está en la landing"; fi
  fi
  if grep -q "${slug}.impultienda.ar/checkout" /tmp/_impul_landing.html; then
    echo "✅ la landing linkea a ${slug}.impultienda.ar/checkout"
  elif grep -q "${slug}.impultienda.ar" /tmp/_impul_landing.html; then
    echo "⚠️  la landing linkea a la tienda pero NO a /checkout (revisar el href del botón)"
  else
    echo "❌ la landing no linkea a ${slug}.impultienda.ar"
  fi
  if grep -q 'location.search' /tmp/_impul_landing.html; then
    echo "✅ la landing arrastra location.search (UTM/fbclid) al checkout"
  else
    echo "⚠️  no se ve location.search en la landing: los UTM pueden morir en el clic a comprar"
  fi
fi
