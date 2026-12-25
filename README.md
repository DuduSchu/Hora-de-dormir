# Hora de Dormir

Placa de aviso que **pisca no canto superior direito** quando anoitece no Minecraft Java, com um canto de grilo. Sem mod: só recursos oficiais do jogo. Testado na **26.4.1**.

![Demonstração](docs/demonstracao.gif)

## Instalar

Baixe [`dist/HoraDeDormir.zip`](dist/HoraDeDormir.zip) e **não descompacte**. O mesmo arquivo vai em **dois lugares**:

| Parte | O que faz | Onde colocar |
|---|---|---|
| Pacote de recursos | O desenho da placa e o som | `.minecraft/resourcepacks/` (uma vez só) |
| Pacote de dados | Percebe que anoiteceu | `.minecraft/saves/NOME_DO_MUNDO/datapacks/` (em cada mundo) |

1. Faça uma cópia da pasta do seu mundo antes (backup).
2. No Windows, aperte `Win + R`, digite `%appdata%\.minecraft` e dê Enter.
3. Com o **mundo fechado**, copie o `.zip` para as duas pastas da tabela.
4. No jogo: **Opções > Pacotes de recursos** e ative o "Hora de Dormir".
5. Abra o mundo. Pronto.

Para conferir na hora, em um mundo com comandos liberados: `/function hora_de_dormir:testar`

## Como se comporta

- Avisa quando a cama passa a funcionar: hora 12542 do jogo, ou 12010 com chuva.
- A placa aparece 4 vezes, por cerca de 30 segundos no total, e para. Se amanhecer (ou você dormir), para antes.
- Um grilo canta junto com a placa. O volume segue **Opções > Música e sons > Ambiente**.
- Só avisa no mundo normal. No Nether e no End a cama explode; ao voltar de lá à noite, o aviso aparece.
- Funciona no modo sobrevivência, sem liberar comandos.
- Em servidor de outra pessoa, só funciona se o dono instalar o pacote de dados.

## Remover ou resolver problemas

- **Remover:** com o mundo fechado, apague o `.zip` das duas pastas.
- **Quadrado roxo e preto no aviso:** falta ativar o pacote de recursos (passo 4).
- **O mundo não abre após atualizar o Minecraft:** a Mojang pode mudar o formato dos pacotes de dados. Clique em **Voltar**, apague o `.zip` da pasta `datapacks` e abra de novo.

## Mudar

| Quero mudar | Arquivo |
|---|---|
| Desenho e texto | `ferramentas/gerar.py` |
| Som do grilo e volume | `ferramentas/gerar_som.py` |
| Tirar o som | Apagar a linha `playsound` em `pacote/data/hora_de_dormir/function/mostrar.mcfunction` |
| Velocidade do pisca | `frametime` em `pacote/assets/hora_de_dormir/textures/item/placa.png.mcmeta` (20 = 1 segundo) |
| Horário do aviso | `pacote/data/hora_de_dormir/function/verificar.mcfunction` |
| Quantas vezes aparece | `pacote/data/hora_de_dormir/function/avisar.mcfunction` |

Depois, rode `python3 ferramentas/gerar.py` para refazer o `.zip`.
