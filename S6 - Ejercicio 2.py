encuestados_referendum = [1, 0, 1, 1, 0, 1]
encuestados_reeleccion = [1, 1, 0, 1, 0, 0]
departamentos = ["Lima", "Cusco", "Arequipa", "Piura", "Trujillo"]
votos_bicameralidad = [500, 300, 200, 100, 150]

# 1. Cuántos están de acuerdo con el referéndum
acuerdo_referendum = encuestados_referendum.count(1)

# 2. Porcentaje de acuerdo con la no reelección
porc_reeleccion = (encuestados_reeleccion.count(1) / len(encuestados_reeleccion)) * 100

# 3. Votos bicameralidad en Lima
votos_lima = votos_bicameralidad[departamentos.index("Lima")]

# 4. Porcentaje de votos en Arequipa
votos_arequipa = votos_bicameralidad[departamentos.index("Arequipa")]
porc_arequipa = (votos_arequipa / sum(votos_bicameralidad)) * 100

print("1️⃣ A favor del referéndum:", acuerdo_referendum)
print("2️⃣ % No reelección:", round(porc_reeleccion, 2), "%")
print("3️⃣ Votos en Lima:", votos_lima)
print("4️⃣ % Votos Arequipa:", round(porc_arequipa, 2), "%")