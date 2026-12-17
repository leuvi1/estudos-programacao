funcionario = {
    "nome": "Ricardo",
    "idade": 32,
    "salario": 4200,
    "departamento": "Suporte"
}
funcionario["salario"] = 5500
funcionario["cargo"] = "Analista de TI"
del funcionario["idade"]
for chave, valor in funcionario.items():
    if chave == "salario":
        print(f"Salário: R$ {valor:.2f}")
    else:
        print(f"{chave}: {valor}")
quantidade = len(funcionario)
print(f"Quantidade de chaves: {quantidade}")
total = funcionario["salario"] * 12
print(f"Salário a anual: R$ {total:.2f}")
