# Roda uma vez, quando o mundo abre: cria os contadores e liga o relógio.
scoreboard objectives add hdd.tempo dummy
scoreboard objectives add hdd.avisos dummy
scoreboard players set #era_noite hdd.tempo 0
schedule function hora_de_dormir:verificar 1s replace
