Nome = input('Digite seu nome: ') 
valor_da_conta = float(input('Digite valor da sua conta: '))
fatura_do_cartao = float(input('Digite valor da fatura: '))
saldo_atual =  valor_da_conta -fatura_do_cartao 
if valor_da_conta > fatura_do_cartao :
  print('Ola senhor %s' % Nome + ' seu saldo atual é de %.2f' % saldo_atual)
else : 
  print('Saldo insuficente')
    