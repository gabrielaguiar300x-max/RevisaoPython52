q = int(input("Digite a quantidade de valores (q > 0): "))
while q <= 0:
    q = int(input("Valor inválido! Digite novamente (q > 0): "))
numeros = []
for i in range(q):
    num = int(input(f"Digite o {i+1}º número: "))
    numeros.append(num)
maior = max(numeros)
menor = min(numeros)
media = sum(numeros) / q
pares = 0
impares = 0
for n in numeros:
    if n % 2 == 0:
        pares += 1
    else:
        impares += 1
print("\n--- RESULTADOS ---")
print(f"Maior número: {maior}")
print(f"Menor número: {menor}")
print(f"Média: {media:.2f}")
print(f"Quantidade de pares: {pares}")
print(f"Quantidade de ímpares: {impares}")
