def conversor_moedas():

    origem = input("Digite a moeda de origem (ex.: USD, EUR): ").upper().strip()
    destino = input("Digite a moeda de destino (ex.: JPY, BRL): ").upper().strip()
    valor = float(input(f"Digite o valor em {origem}: "))
    cotacao = float(input(f"Digite o valor da cotação de {origem} para {destino}: "))

    conversao = valor * cotacao

    print(f"\n {valor:.2f} {origem} = {conversao:.2f} {destino} ")

conversor_moedas()