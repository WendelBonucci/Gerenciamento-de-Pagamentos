# Sistema de Gerenciamento de Pagamentos 
print('{:=^40}'.format(' Cheiva CakeS '))
preço = float(input('Valor do Pedido: R$'))
print()
print('''Formas de Pagamentos:
    [ 1 ] À vista no dinheiro/PIX.
    [ 2 ] À visto no cartão de crédito.
    [ 3 ] Em 2x no Cartão.
    [ 4 ] Em 3x ou mais no Cartão.
    ''')
print()
opcao = int(input('Qual foi a forma de pagamento do Cliente? : '))

if opcao == 1:
    total = preço - (preço * 10 / 100)
elif opcao == 2:
    total = preço - (preço * 5 / 100)
elif opcao == 3:
    total = preço
    parcela = total / 2
    print('Sua compra será parcelada em 2x de R${:.2f} Sem Juros'.format(parcela))
elif opcao == 4:
    total = preço + (preço * 20 / 100)
    totalparc = int(input('Qunatas Parcelas? '))
    parcela = total / totalparc
    print('Sua compra será parcelada em {}x de R${:.2f} Com Juros!!'.format(totalparc, parcela))
else:
    total = preço
    print('Opção de Pagamento Inválida. Por favor, tente novament.')

print('Sua compra de R${:.2f} vai custar um valor de: R${:.2f} no total.'.format( preço, total ))