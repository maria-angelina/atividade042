# Cadastro de Produtos
# Peça o nome e preço de 5 produtos usando um laço for.
# Ao final, exiba o nome de todos e a soma total dos preços.
soma_total = 0
produtos = []
for i in range(1, 6):
    nome = str(input(f"digite o nome do produto {i}: "))
    preco = float(input(f"digite o preço do produto{i}: R$"))

    produtos.append(nome)
    soma_total += preco
print("lista de produtos cadastrados")
for nome in produtos:
    print(nome)
print(f"soma total dos preços: R${soma_total:.2f}")