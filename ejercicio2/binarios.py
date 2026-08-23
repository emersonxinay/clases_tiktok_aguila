numero = 90
binario = ""

while numero > 0:
    residuo = numero % 2
    binario = str(residuo) + binario
    numero = numero // 2

while len(binario) < 8:
    binario = "0" + binario

print(binario)