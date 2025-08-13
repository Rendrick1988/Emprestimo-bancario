# Programa de Aprovação de Empréstimo Bancário para Compra de Casa

Este programa em Python ajuda a decidir se um empréstimo bancário para comprar uma casa pode ser aprovado ou não, com base em algumas regras simples.

## Como funciona?

O programa pede que o usuário informe:
- O valor da casa que deseja comprar.
- O salário mensal.
- A quantidade de anos para pagar o empréstimo.

Depois, calcula o valor da prestação mensal, dividindo o valor da casa pelo número total de meses que a pessoa quer pagar.

O programa verifica se o valor da prestação mensal é maior que 30% do salário informado.  
- Se a prestação for **menor ou igual a 30% do salário**, o empréstimo é aprovado.  
- Se a prestação ultrapassar 30% do salário, o empréstimo é negado.

## Por que isso é importante?

Essa regra é usada para garantir que o valor da prestação não comprometa demais o orçamento mensal do cliente, ajudando a evitar dívidas que ele não possa pagar.

## Como usar

Basta executar o programa e responder às perguntas no terminal. O resultado mostrará se o empréstimo foi aprovado ou não, junto com o valor da prestação ou o limite aprovado.

---

Este projeto é uma boa prática para quem está aprendendo Python e quer entender como usar entrada de dados, cálculos simples e estruturas condicionais.
