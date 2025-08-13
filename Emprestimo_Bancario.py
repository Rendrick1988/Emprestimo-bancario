# Esecreva um programa para aprovar um emprestimo bancario para compra de 
# uma casa. O programa deve perguntar o valor da casa a comprar,o salario e
# quantidade de anos a pagar.
# O valor da prestação mensal não pode ser superior a 30% do salario.
# Calcule o valor da prestação como sendo o valor da casa a comprar dividido,
# pelo numeros de meses a pagar.

valor_casa = float(input("Digite o valor da casa a comprar:R$ "))
salario = float(input("Digite seu salario mensal: R$ "))
anos_a_pagar = int(input("Digite a quantidade de anos para pagar : "))

#Calcular o numero de meses e o valor das prestações a pagar.

meses = anos_a_pagar * 12
prestacao = valor_casa / meses 

# verificar se o valor da prestação é superior a 30% do salario.

limite = salario * 0.3
print("\n=====Resultado=====")
#verificando a condição se é igual ou menor que limite,senão,emprestimo negado.
if prestacao <= limite: # se 
    print("Emprestimo  Aprovado.")
    print(f"Valor do emprestimo aprovado com sucesso: R$ {limite:.2f} ")
else:
     print("Emprestimo negado!")
     print(f"valor da prestação do emprestimo ultrapassou os 30% do seu salario: R${prestacao:.2f}")



