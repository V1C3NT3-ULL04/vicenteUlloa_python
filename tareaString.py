candidato1 = "candidato A"
candidato2 = "candidato B"

num_votantes = int(input("Ingrese la cantidad de votantes (maximo 10): "))

if num_votantes > 10:
    print("El maximo permitido es 10. se ajustara a 10 votantes")
    num_votantes=10

votos_c1 = 0
votos_c2 = 0


print(f"\n0pciones: \n1. {candidato1} \n2. {candidato2}")

for i in range(num_votantes):
    voto = input(f"votante{i+1}, Por quien votas? (ingresa 1 o 2): ")

    if voto == "1":
        votos_c1 += 1
    elif voto == "2":
        votos_c2 += 1
    else:
        print(" Voto nulo")

print("\n--- Resultados finales ---")
print(f"{candidato1}: {votos_c1} votos")
print(f"{candidato2}: {votos_c2} votos")