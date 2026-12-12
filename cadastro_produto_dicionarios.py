produto = {
    "nome": "Monitor",
    "marca": "Samsung",
    "preco": 1500,
    "estoque": 12
}
produto["garantia"] = "24 meses"
produto["preco"] = 1300

for chave, valor in produto.items():
    if chave == "preco":
        print(f"{chave}: R$ {valor:.2f}")
    else:
        print(f"{chave}: {valor}")
qtd = len(produto)
print(f"Quantidade de chaves: {qtd}")
total = produto["preco"] * produto["estoque"]
print(f"Valor do total do estoque: R$ {total:.2f}")
