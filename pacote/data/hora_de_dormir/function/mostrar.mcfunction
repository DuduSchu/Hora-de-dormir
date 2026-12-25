# Mostra a placa para este jogador e agenda o recolhimento.
advancement revoke @s only hora_de_dormir:alerta
advancement grant @s only hora_de_dormir:alerta
schedule function hora_de_dormir:recolher 5t replace
