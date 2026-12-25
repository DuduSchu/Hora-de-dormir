![Hora de Dormir](docs/capa.png)

# Hora de Dormir

**Uma placa de aviso pisca na tela, com canto de grilo, assim que anoitece no Minecraft e a cama já pode ser usada.**

Feito só com recursos oficiais do jogo: não é mod e não precisa de Fabric, Forge nem NeoForge.

### [⬇ Baixar HoraDeDormir.zip](https://github.com/DuduSchu/Hora-de-dormir/raw/HEAD/dist/HoraDeDormir.zip)

| Jogo | Versão testada | Onde funciona |
|---|---|---|
| Minecraft **Java** | **26.4.1** | Mundo de um jogador, ou servidor em que o dono instale o pacote |

Não use em versões anteriores à 26.4.1. Não funciona no Bedrock (celular, console e Windows).

## Veja funcionando

![A placa piscando no canto da tela ao anoitecer](docs/demonstracao.gif)

Para ouvir o grilo, [assista ao vídeo com som](docs/demonstracao-com-som.mp4).

## O que ele faz

- **Avisa na hora certa:** quando a cama passa a funcionar (hora 12542 do jogo), ou mais cedo com chuva (12010).
- **Não incomoda:** a placa aparece 4 vezes em cerca de 30 segundos e para. Se você deitar ou amanhecer, para antes.
- **Tem som:** um grilo canta junto com a placa. O volume segue **Opções > Música e sons > Ambiente**.
- **Evita acidentes:** não avisa no Nether nem no End, onde a cama explode. Ao voltar de lá à noite, o aviso aparece.
- **Funciona no sobrevivência**, sem liberar comandos.
- **Não altera as regras do jogo:** blocos, criaturas, itens e a passagem do tempo continuam iguais.

## Instalar

O mesmo arquivo vai em **dois lugares**. **Não descompacte** o `.zip`.

| Parte | O que faz | Onde colocar |
|---|---|---|
| Pacote de recursos | O desenho da placa e o som | `.minecraft/resourcepacks/` (uma vez só) |
| Pacote de dados | Percebe que anoiteceu | `.minecraft/saves/NOME_DO_MUNDO/datapacks/` (em cada mundo) |

1. **Feche o mundo** e faça uma cópia da pasta dele, por segurança.
2. Abra a pasta `.minecraft`:
   - **Windows:** aperte `Win + R`, digite `%appdata%\.minecraft` e dê Enter.
   - **macOS:** no Finder, aperte `Cmd + Shift + G` e digite `~/Library/Application Support/minecraft`.
   - **Linux:** abra `~/.minecraft`.
3. Copie o `HoraDeDormir.zip` para as duas pastas da tabela.
4. No jogo, vá em **Opções > Pacotes de recursos** e ative o "Hora de Dormir".
5. Abra o mundo e espere anoitecer.

Para conferir na hora, em um mundo com comandos liberados: `/function hora_de_dormir:testar`

**Atualizar:** com o jogo fechado, substitua o `.zip` nas duas pastas.
**Remover:** com o mundo fechado, apague o `.zip` das duas pastas.

## Resolver problemas

| O que acontece | O que fazer |
|---|---|
| Aparece um quadrado roxo e preto | Ative o pacote de recursos (passo 4) |
| Anoitece e nada aparece | Confira se o `.zip` está na pasta `datapacks` **desse** mundo |
| A placa aparece sem som | Aumente o volume **Ambiente** e confira se as duas pastas têm a mesma versão do `.zip` |
| O mundo não abre após atualizar o Minecraft | Clique em **Voltar**, apague o `.zip` da pasta `datapacks` e abra de novo |

## Personalizar

| Quero mudar | Arquivo |
|---|---|
| Desenho e texto da placa | `ferramentas/gerar.py` |
| Som do grilo e volume | `ferramentas/gerar_som.py` |
| Tirar o som | Apague a linha `playsound` em `pacote/data/hora_de_dormir/function/mostrar.mcfunction` |
| Velocidade do pisca | `frametime` em `pacote/assets/hora_de_dormir/textures/item/placa.png.mcmeta` (20 = 1 segundo) |
| Horário do aviso | `pacote/data/hora_de_dormir/function/verificar.mcfunction` |
| Quantas vezes aparece | `pacote/data/hora_de_dormir/function/avisar.mcfunction` |

Depois de mudar, com o Python instalado:

```bash
pip install pillow                  # só na primeira vez
python3 ferramentas/gerar.py        # refaz a placa e o .zip
python3 ferramentas/validar.py      # confere se está tudo certo
```

## Como o projeto é organizado

| Pasta | Conteúdo |
|---|---|
| `dist/` | O `.zip` pronto para instalar |
| `pacote/` | O conteúdo do `.zip`: `assets` (desenho e som) e `data` (regras do aviso) |
| `ferramentas/` | Programas que geram e conferem o pacote |
| `docs/` | Imagens e vídeo desta página |

As mudanças de cada versão estão no [histórico](CHANGELOG.md).

## Direitos de uso

© 2026 DuduSchu. Todos os direitos reservados.

Você pode baixar e usar no seu próprio jogo. Para compartilhar cópias ou versões modificadas, peça autorização ao autor. O desenho e o som são próprios do projeto.

Não é um produto oficial do Minecraft. Não foi aprovado pela Mojang ou pela Microsoft, nem é associado a elas.
