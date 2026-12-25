#!/usr/bin/env python3
"""Cria o canto de grilo do aviso (som próprio, gerado por cálculo).
Uso: python3 ferramentas/gerar_som.py   (precisa de numpy e do ffmpeg)
Depois rode ferramentas/gerar.py para refazer o .zip."""
import subprocess
from pathlib import Path
import numpy as np

SAIDA = Path(__file__).resolve().parent.parent / "pacote/assets/hora_de_dormir/sounds/grilo.ogg"
TAXA = 48000      # amostras por segundo
DURACAO = 5.5     # segundos: o mesmo tempo que a placa fica na tela
VOLUME = 0.25     # 0 a 1: aumente para um grilo mais alto


def grilo(tom, intervalo, inicio, semente):
    """Um grilo: 'cri' curto de 4 pulsos, repetido com pequenas variações."""
    sorte = np.random.default_rng(semente)
    som = np.zeros(int(TAXA * DURACAO))
    t0 = inicio
    while t0 < DURACAO - 0.2:
        forca = sorte.uniform(0.8, 1.0)
        for p in range(4):
            n = int(TAXA * 0.022)
            t = np.arange(n) / TAXA
            # o tom cai um pouco dentro de cada pulso, como no grilo real
            fase = 2 * np.pi * (tom * t - 0.5 * 6000 * t**2)
            onda = np.sin(fase) + 0.12 * np.sin(2 * fase)
            i = int(TAXA * (t0 + p * 0.032))
            som[i:i + n] += onda * np.hanning(n) * forca * (0.6, 0.85, 1.0, 0.9)[p]
        t0 += intervalo * sorte.uniform(0.94, 1.06)
    return som


def main():
    perto, longe = grilo(4500, 0.42, 0.15, 1), grilo(4150, 0.57, 0.40, 2) * 0.35
    # estéreo: um grilo mais à esquerda, outro mais longe à direita
    som = np.stack([perto + 0.3 * longe, 0.6 * perto + longe], axis=1)
    rampa = np.ones(len(som))
    n = int(TAXA * 0.8)
    rampa[:n], rampa[-n:] = np.linspace(0.3, 1, n), np.linspace(1, 0, n)
    som *= rampa[:, None]
    som *= VOLUME / np.abs(som).max()
    SAIDA.parent.mkdir(parents=True, exist_ok=True)
    subprocess.run(
        ["ffmpeg", "-loglevel", "error", "-y", "-f", "f32le", "-ar", str(TAXA), "-ac", "2", "-i", "-",
         "-c:a", "libvorbis", "-q:a", "4", "-fflags", "+bitexact", "-flags:a", "+bitexact", str(SAIDA)],
        input=som.astype("<f4").tobytes(), check=True)


if __name__ == "__main__":
    main()
