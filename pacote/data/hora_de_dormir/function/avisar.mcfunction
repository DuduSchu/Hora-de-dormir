# Conta os segundos deste jogador na noite e mostra a placa 4 vezes, a cada 7 s.
scoreboard players add @s hdd.avisos 1
execute if score @s hdd.avisos matches 1 run function hora_de_dormir:mostrar
execute if score @s hdd.avisos matches 8 run function hora_de_dormir:mostrar
execute if score @s hdd.avisos matches 15 run function hora_de_dormir:mostrar
execute if score @s hdd.avisos matches 22 run function hora_de_dormir:mostrar
