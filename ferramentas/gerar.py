#!/usr/bin/env python3
"""Desenha a placa e monta dist/HoraDeDormir.zip.
Uso: python3 ferramentas/gerar.py   (precisa do Pillow: pip install pillow)
Só rode isto se quiser mudar o desenho; para jogar, basta o .zip pronto."""
import random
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
        x += 6 * esc if letra != " " else 3 * esc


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
    """Um quadro da animação, 320x64 (2 pixels = 1 pixel de interface, ou seja, 160x32 na tela)."""
    im = Image.new("RGBA", (320, 64), PRETO)
    d = ImageDraw.Draw(im)
    borda, fundo, tinta = (VERMELHO, AMARELO, PRETO) if aceso else (AMARELO, VERMELHO, BRANCO)
    d.rectangle([0, 0, 319, 63], outline=borda)
    d.rectangle([1, 1, 318, 62], outline=borda)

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
    texto(d, 76, 22, "HORA DE DORMIR", cor, 3)
    return im


def capa(placa):
    """Imagem de apresentação do GitHub (1280x640): a placa sobre um céu noturno."""
    ceu = Image.new("RGB", (160, 80), "#0b1030")
    d = ImageDraw.Draw(ceu)
    for y in range(80):                                   # céu clareando perto do horizonte
        d.line([0, y, 159, y], fill=(11 + y // 4, 16 + y // 5, 48 + y // 2))
    sorte = random.Random(7)                              # sempre as mesmas estrelas
    for _ in range(70):
        d.point([sorte.randrange(160), sorte.randrange(62)], fill=sorte.choice(["#ffffff", "#aab4e8", "#6d78b8"]))
    d.rectangle([132, 8, 143, 19], fill="#e8ecf5")        # lua quadrada
    d.rectangle([135, 11, 137, 13], fill="#c3cadb")
    d.rectangle([139, 15, 141, 16], fill="#c3cadb")
    for x in range(0, 160, 8):                            # chão em blocos
        topo = 68 + sorte.randrange(3) * 2
        d.rectangle([x, topo, x + 7, 79], fill="#1d2b1a")
        d.rectangle([x, topo, x + 7, topo + 1], fill="#2f4a27")
    ceu = ceu.resize((1280, 640), Image.NEAREST)
    ceu.paste(placa.convert("RGB").resize((960, 192), Image.NEAREST), (160, 224))
    return ceu


def main():
    TEXTURAS.mkdir(parents=True, exist_ok=True)
    quadros = [quadro(True), quadro(False)]
    folha = Image.new("RGBA", (320, 128))
    for i, q in enumerate(quadros):
        folha.paste(q, (0, 64 * i))
    folha.save(TEXTURAS / "placa.png")

    icone = quadros[0].crop((4, 0, 68, 64)).resize((128, 128), Image.NEAREST)
    icone.save(PACOTE / "pack.png")

    capa(quadros[0]).save(RAIZ / "docs/capa.png", optimize=True)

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
