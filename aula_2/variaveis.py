""" Variáveis em Python """

# variáveis são usadas para armazenar valores na memória


""" Para que servem """

# guardar dados para uso posterior
# evitar repetição de valores
# tornar o código mais organizado e legível


""" Criando variáveis """

# não precisa declarar tipo

nome = "Ulisses"
idade = 25
altura = 1.75
ativo = True


""" Usando variáveis """

print(nome)
print(idade)

# usando em operações
print(idade + 5)


""" Reatribuição """

idade = 30
print(idade)


""" Tipagem dinâmica """

# o tipo pode mudar

valor = 10      # int
valor = "dez"   # str

print(valor)


""" Nomeação de variáveis """

# regras:
# deve começar com letra ou _
# não pode começar com número
# não pode ter espaço
# não usar palavras reservadas

# exemplos válidos
nome_usuario = "Ulisses"
idade2 = 25
_total = 100

nome_completo = "Ulisses"


# exemplos inválidos
# 2idade = 25
# nome completo = "Ulisses"
# class = "teste"




""" Boas práticas """

# usar nomes claros
nome = "Ulisses"
name = "Nome da pessoa"
preco_produto = 10.5

# evitar nomes genéricos
# x = 10  (ruim)

y = 45


""" Convenção (snake_case) """

# padrão em Python
nome_completo = "Ulisses Albardeiro"


""" Constantes (convenção) """

# Python não tem constante real, mas usa-se maiúsculo
PI = 3.14



""" Resumo """

# variáveis armazenam valores
# não precisam de tipo declarado
# podem mudar de tipo (tipagem dinâmica)
# nomes devem ser claros e seguir regras