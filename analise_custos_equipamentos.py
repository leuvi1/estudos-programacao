equipamentos = [1200, 3500, 800, 4800, 2100, 600]
quantidade = len(equipamentos)
total = sum(equipamentos)
print(f"Quantidade de equipamentos: {quantidade}")
print(f"Custo total: R$ {total:.2f}")
if quantidade > 0:
    media = total / quantidade  
    print(f"Custo médio: R$ {media:.2f}")
    maior = max(equipamentos)   
    menor = min(equipamentos) 
    print(f"Equipamento mais caro: R$ {maior:.2f}")
    print(f"Equipamento mais barato: R$ {menor:.2f}")
else:
    print("Não existe equipamento cadastrado.")    
