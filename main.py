import cadastro

print ("-" * 5)
print ("Cadastro de Aluno!")
print ("-" * 5)

# Entrada de Dados
nome_input = input("Digite o nome do Aluno: ")
nota_input = float(input("Digite a Nota do Aluno: "))

# Processamento
novo_aluno = cadastro.inserir (nome_input, nota_input)

# Saída
print("\n Gerando ficha do Aluno")
cadastro.exibir_detalhe(novo_aluno)