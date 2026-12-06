#!/usr/bin/env python3
"""Verificar (CI de UICascaron.Documentacion): cada enlace markdown relativo de los .md versionados apunta a un
archivo o carpeta que existe. No se revisan las URL, las anclas solas ni las rutas que empiezan con «/» (son rutas
del workspace de la casa: este repo es privado). Sale con 1 y la lista si hay enlaces rotos."""
import pathlib
import re
import subprocess
import sys
import urllib.parse

raiz = pathlib.Path(subprocess.check_output(["git", "rev-parse", "--show-toplevel"], text=True).strip())
archivos = subprocess.check_output(["git", "ls-files", "*.md"], cwd=raiz, text=True).split()
enlace = re.compile(r"\]\(\s*<?([^)\s>]+)>?(?:\s+\"[^\"]*\")?\s*\)")
rotos = []
for nombre in archivos:
    archivo = raiz / nombre
    texto = archivo.read_text(encoding="utf-8")
    texto = re.sub(r"```.*?```", "", texto, flags=re.S)  # los bloques de código no son enlaces
    for m in enlace.finditer(texto):
        destino = m.group(1)
        if re.match(r"^[a-z][a-z0-9+.-]*:", destino, re.I) or destino.startswith(("#", "/")):
            continue
        ruta = urllib.parse.unquote(destino.split("#", 1)[0])
        if ruta and not (archivo.parent / ruta).exists():
            rotos.append(f"{nombre}: {destino}")
print(f"{len(archivos)} archivos .md revisados; {len(rotos)} enlaces relativos rotos")
for r in rotos:
    print("  ROTO", r)
sys.exit(1 if rotos else 0)
