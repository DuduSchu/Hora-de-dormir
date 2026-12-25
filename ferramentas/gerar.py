#!/usr/bin/env python3
"""Desenha a placa e monta dist/HoraDeDormir.zip.
Uso: python3 ferramentas/gerar.py   (precisa do Pillow: pip install pillow)
Só rode isto se quiser mudar o desenho; para jogar, basta o .zip pronto."""
import zipfile
from pathlib import Path
from PIL import Image, ImageDraw

RAIZ = Path(__file__).resolve().parent.parent
PACOTE = RAIZ / "pacote"
TEXTURAS = PACOTE / "assets/hora_de_dormir/textures/item"

PRETO, AMARELO, VERMELHO, BRANCO = "#141414", "#ffcc00", "#e01b1b", "#ffffff"

# Letras 5x7 desenhadas à mão ("#" = pixel aceso)
LETRAS = {
    "H": "#...# #...# #...# ##### #...# #...# #...#",
    "O": ".###. #...# #...# #...# #...# #...# .###.",
    "R": "####. #...# #...# ####. #.#.. #..#. #...#",
    "A": ".###. #...# #...# ##### #...# #...# #...#",
    "D": "####. #...# #...# #...# #...# #...# ####.",
    "E": "##### #.... #.... ####. #.... #.... #####",
    "M": "#...# ##.## #.#.# #.#.# #...# #...# #...#",
    "I": ".###. ..#.. ..#.. ..#.. ..#.. ..#.. .###.",
}


def texto(d, x, y, frase, cor, esc):
    """Escreve a frase com cada pixel ampliado 'esc' vezes."""
    for letra in frase:
        if letra != " ":
            for j, linha in enumerate(LETRAS[letra].split()):
                for i, p in enumerate(linha):
                    if p == "#":
                        d.rectangle([x + i * esc, y + j * esc, x + (i + 1) * esc - 1, y + (j + 1) * esc - 1], fill=cor)
        x += 6 * esc if letra != " " else 4 * esc


def triangulo(d, cx, topo, altura, meia_base, cor):
    """Triângulo em degraus, no estilo pixelado do jogo."""
    for j in range(altura):
        m = round(meia_base * j / (altura - 1))
        d.line([cx - m, topo + j, cx + m, topo + j], fill=cor)


def zzz(d, x, y, n, cor):
    """Um 'Z' de sono com n pixels de lado."""
    d.line([x, y, x + n - 1, y], fill=cor)
    d.line([x, y + n - 1, x + n - 1, y + n - 1], fill=cor)
    for i in range(n):
        d.point([x + n - 1 - i, y + i], fill=cor)


def quadro(aceso):
    """Um quadro da animação, 160x64 (1 pixel = 1 pixel de interface)."""
    im = Image.new("RGBA", (160, 64), PRETO)
    d = ImageDraw.Draw(im)
    borda, fundo, tinta = (VERMELHO, AMARELO, PRETO) if aceso else (AMARELO, VERMELHO, BRANCO)
    d.rectangle([0, 0, 159, 63], outline=borda)
    d.rectangle([1, 1, 158, 62], outline=borda)

    # Placa de trânsito triangular
    cx = 36
    triangulo(d, cx, 5, 54, 31, borda)
    triangulo(d, cx, 13, 42, 23, fundo)

    # Pessoa dormindo na cama
    d.rectangle([20, 42, 21, 53], fill=tinta)             # cabeceira
    d.rectangle([20, 49, 52, 50], fill=tinta)             # estrado
    d.rectangle([51, 46, 52, 53], fill=tinta)             # pé da cama
    d.rectangle([23, 46, 29, 48], fill="#ffffff" if aceso else "#ffe680")  # travesseiro
    d.rectangle([24, 40, 30, 46], fill="#c68e6c")         # rosto
    d.rectangle([24, 40, 30, 41], fill="#3b2412")         # cabelo
    d.rectangle([24, 42, 24, 43], fill="#3b2412")
    d.line([26, 44, 27, 44], fill="#3b2412")              # olhos fechados
    d.line([29, 44, 30, 44], fill="#3b2412")
    d.rectangle([31, 44, 50, 48], fill="#b01010" if aceso else "#7a0000")  # cobertor
    d.rectangle([31, 44, 33, 48], fill=BRANCO)            # dobra do lençol
    zzz(d, 33, 35, 5, tinta)
    zzz(d, 38, 27, 4, tinta)
    zzz(d, 35, 21, 3, tinta)

    cor = AMARELO if aceso else BRANCO
    texto(d, 77, 12, "HORA DE", cor, 2)
    texto(d, 77, 36, "DORMIR", cor, 2)
    return im


def main():
    TEXTURAS.mkdir(parents=True, exist_ok=True)
    quadros = [quadro(True), quadro(False)]
    folha = Image.new("RGBA", (160, 128))
    for i, q in enumerate(quadros):
        folha.paste(q, (0, 64 * i))
    folha.save(TEXTURAS / "placa.png")

    icone = quadros[0].crop((4, 0, 68, 64)).resize((128, 128), Image.NEAREST)
    icone.save(PACOTE / "pack.png")

    (RAIZ / "dist").mkdir(exist_ok=True)
    with zipfile.ZipFile(RAIZ / "dist/HoraDeDormir.zip", "w", zipfile.ZIP_DEFLATED) as z:
        for f in sorted(PACOTE.rglob("*")):
            if f.is_file():
                # data fixa: o mesmo conteúdo gera sempre o mesmo zip
                info = zipfile.ZipInfo(f.relative_to(PACOTE).as_posix(), (2026, 1, 1, 0, 0, 0))
                info.compress_type = zipfile.ZIP_DEFLATED
                info.external_attr = 0o644 << 16
                z.writestr(info, f.read_bytes())


if __name__ == "__main__":
    main()
