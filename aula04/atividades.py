#sistema de compras

valor = (float(input('digite o valor da sua compra: ')))

if valor > 250:
   desconto =  valor * 0.16
   Valor_final = valor - desconto
   print(f'O valor final com desconto é: {Valor_final} ')
else:
   print(f'O valor final é: {valor} ')

 