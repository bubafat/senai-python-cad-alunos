# Inserir um registro
# Aterar um registro
# deletar um registro
# consulta um registro

def inserir (nome,nota):
    aluno = {
        "nome": nome,
        "nota": nota,
        "status": "Aprovado" if nota >= 6 else "Reprovado"
    }
    return aluno
def exibir_detalhe(aluno):
    print("-"*10)
    print(f"Aluno: {aluno['nome']}\n")
    print(f"Nota: {aluno['nota']} \n")
    print(f"Situação: {aluno['status']} \n")
    print("-" * 10)


