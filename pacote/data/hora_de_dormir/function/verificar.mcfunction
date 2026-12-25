# Roda 1 vez por segundo (leve: não pesa no jogo).
schedule function hora_de_dormir:verificar 1s replace

# Lê a hora do dia (0 a 23999) e decide se já dá para dormir.
# Céu limpo: 12542 a 23459. Com chuva o horário muda (arquivo chuva.mcfunction).
execute store result score #hora hdd.tempo run time of minecraft:overworld query minecraft:day
scoreboard players set #noite hdd.tempo 0
execute if score #hora hdd.tempo matches 12542..23459 run scoreboard players set #noite hdd.tempo 1
function hora_de_dormir:chuva

# Noite nova: zera a contagem de todos os jogadores.
execute if score #noite hdd.tempo matches 1 if score #era_noite hdd.tempo matches 0 run scoreboard players reset * hdd.avisos
scoreboard players operation #era_noite hdd.tempo = #noite hdd.tempo

# De noite, avisa quem está acordado e no mundo normal (no Nether e no End a cama explode).
execute if score #noite hdd.tempo matches 1 as @a[nbt={SleepTimer:0s}] at @s if dimension minecraft:overworld run function hora_de_dormir:avisar
