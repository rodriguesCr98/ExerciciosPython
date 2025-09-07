

distancia = float (input("Digite a distância da viagem (Km): "))
consumo = float (input("Digite o consumo do carro (Km/Litro): "))
preço_combustivel = float (input("Digite o preço do combustivel (Litro): "))

litragem = distancia/consumo
custo_geral = litragem * preço_combustivel

print("O custo da viagem será de: R$", round(custo_geral,2))