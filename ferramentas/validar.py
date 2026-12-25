#!/usr/bin/env python3
"""Confere o pacote antes de publicar (um JSON quebrado pode impedir o mundo de abrir).
Uso: python3 ferramentas/validar.py   (não precisa instalar nada)"""
import json
import re
import sys
import zipfile
from pathlib import Path

RAIZ = Path(__file__).resolve().parent.parent
PACOTE = RAIZ / "pacote"
FUNCOES = PACOTE / "data/hora_de_dormir/function"
erros = []

# 1. Todo arquivo JSON precisa estar bem escrito
for f in sorted(PACOTE.rglob("*")):
    if f.suffix in (".json", ".mcmeta"):
        try:
            json.loads(f.read_text(encoding="utf-8"))
        except ValueError as e:
            erros.append(f"JSON inválido em {f.relative_to(RAIZ)}: {e}")

# 2. Toda função chamada precisa existir
chamadas = [(f, f.read_text(encoding="utf-8")) for f in FUNCOES.glob("*.mcfunction")]
carga = PACOTE / "data/minecraft/tags/function/load.json"
for f, texto in chamadas + [(carga, carga.read_text(encoding="utf-8"))]:
    padrao = r'"hora_de_dormir:(\w+)"' if f == carga else r"function hora_de_dormir:(\w+)"
    for nome in re.findall(padrao, texto):
        if not (FUNCOES / f"{nome}.mcfunction").is_file():
            erros.append(f"{f.name} chama a função '{nome}', que não existe")

# 3. O .zip de download precisa ser igual à pasta pacote/
esperado = {f.relative_to(PACOTE).as_posix(): f.read_bytes() for f in PACOTE.rglob("*") if f.is_file()}
with zipfile.ZipFile(RAIZ / "dist/HoraDeDormir.zip") as z:
    no_zip = {n: z.read(n) for n in z.namelist()}
for nome in sorted(esperado.keys() | no_zip.keys()):
    if esperado.get(nome) != no_zip.get(nome):
        erros.append(f"O .zip está diferente de pacote/ em: {nome} (rode ferramentas/gerar.py)")

print("\n".join(f"ERRO: {e}" for e in erros) or f"Tudo certo: {len(esperado)} arquivos conferidos.")
sys.exit(bool(erros))
