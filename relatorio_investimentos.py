investimentos = [
    {"nome": "Servidor", "valor": 15000},
    {"nome": "Computadores", "valor": 8500},
    {"nome": "Switch", "valor": 2500},
    {"nome": "Licenças", "valor": 4200},
    {"nome": "Cabeamento", "valor": 1800}
]
contador = 0
acumulador = 0
try:
    limite = float(input("Informe o valor: "))
except ValueError:
    print("Digite um valor válido.")
    raise SystemExit
for investimento in investimentos:
    if investimento["valor"] >= limite:
        print(f"Nome: {investimento['nome']} | Valor: R$ {investimento['valor']:.2f}")
        contador += 1
        acumulador += investimento['valor']
print(f"Quantidade: {contador}")
print(f"Total: R$ {acumulador:.2f}")
if contador > 0:
    media = acumulador / contador
    print(f"Média: R$ {media:.2f}")
else:
    print("Nnehum investimento realizado.")
