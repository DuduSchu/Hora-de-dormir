# Com chuva dá para dormir um pouco antes (12010) e até mais tarde (23991).
execute if score #hora hdd.tempo matches 12010..23991 if predicate {type:"minecraft:weather_check",raining:true} run scoreboard players set #noite hdd.tempo 1
