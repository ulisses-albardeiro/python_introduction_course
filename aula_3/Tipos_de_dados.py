""" Tipos de dados em Python """

# Tipos de dados definem o tipo de valor que uma variável pode armazenar


""" Tipos básicos """

# int -> números inteiros ==  1
# float -> números com casas decimais == 1.0
# str -> texto (string) == "1"
# bool -> verdadeiro ou falso == False ou True


""" Exemplos """

numero = 10          # int
preco = 19.90        # float
nome = "Ulisses"     # str
ativo = False         # bool


""" Verificando o tipo """

# função type() retorna o tipo da variável

print(type(numero))   # int
print(type(preco))    # float
print(type(nome))     # str
print(type(ativo))    # bool


""" Operações básicas """

# soma
print(10 + 5)

# concatenação de string
print("Olá " + nome)


""" Conversão de tipos (casting) """


# int para string
numero_str = str(10) # "10"


# string para int
numero_int = int("20")

# int para float
numero_float = float(10)


""" Entrada de dados """

# input sempre retorna string

idade = input("Digite sua idade: ")

# converter para inteiro
idade = int(idade)


""" Cuidado com erros """

# isso gera erro:
# int("abc")

# sempre validar entrada do usuário


""" Resumo """

# Python possui tipos básicos simples e diretos
# type() permite identificar o tipo
# casting permite conversão entre tipos
# input sempre retorna string