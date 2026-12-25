# Mostra a placa e toca o grilo para este jogador e agenda o recolhimento.
advancement revoke @s only hora_de_dormir:alerta
advancement grant @s only hora_de_dormir:alerta
schedule function hora_de_dormir:recolher 5t replace

# Som do aviso (volume: Opções > Música e sons > Ambiente). Para ficar sem som, apague a linha abaixo.
playsound hora_de_dormir:grilo ambient @s ~ ~ ~
