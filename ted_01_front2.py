maior_altura = 0
menor_altura = float('inf')

soma_masculino = 0
cont_masculino = 0
cont_feminino = 0

for i in range(1, 16):
    print(f"\nPessoa {i}")

    altura = float(input("Digite a altura (em metros): "))
    genero = input("Digite o gênero (M para Masculino / F para Feminino): ").strip().upper()

    if altura > maior_altura:
        maior_altura = altura

    if altura < menor_altura:
        menor_altura = altura

    if genero == 'M':
        soma_masculino += altura
        cont_masculino += 1

    elif genero == 'F':
        cont_feminino += 1
    else:
        print("Gênero inválido")

if cont_masculino > 0:
    media_masculino = soma_masculino / cont_masculino
else:
    media_masculino = 0

print("\n RESULTADOS: ")
print(f"Maior altura do grupo: {maior_altura:.2f} m")
print(f"Menor altura do grupo: {menor_altura:.2f} m")
print(f"Média de altura dos homens: {media_masculino:.2f} m")
print(f"Número de mulheres: {cont_feminino}")