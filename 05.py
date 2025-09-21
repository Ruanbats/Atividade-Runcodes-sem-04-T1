#Entrada de dados
print("Digite o valor, respectivamente, da altura, do comprimento e da largura da sala em metros. Para obter o valor da área do piso da sala, o volume da sala e área das paredes da sala.")
print("Altura da sala:")
valor_altura = float(input().strip("M, metros"))
print("Comprimento da sala:")
comprimento = float(input().strip("M, metros"))
print("Largura da sala:")
largura = float(input().strip("M, metros"))

#Processamento
area_do_piso = (largura * comprimento)
volume_da_sala = (largura * comprimento * valor_altura)
area_das_paredes = (2 * valor_altura * largura + 2 * valor_altura * comprimento)

#Saida de dados
print(f"A área do piso correspodente é igual a {area_do_piso} metros")
print(f"O volume da sala correspodente é igual a {volume_da_sala} metros cúbicos")
print(f"A área das paredes correspondente é igual a {area_das_paredes} metros")
