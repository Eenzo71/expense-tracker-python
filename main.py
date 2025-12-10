import json
import os

ARQUIVO_DADOS = 'despesas.json'

def carregar_dados():
    """Lê o arquivo JSON se ele existir, senão retorna uma lista vazia."""
    if os.path.exists(ARQUIVO_DADOS):
        with open(ARQUIVO_DADOS, 'r', encoding='utf-8') as arquivo:
            try:
                return json.load(arquivo)
            except json.JSONDecodeError:
                return []
    return []

def salvar_dados(despesas):
    """Escreve a lista de despesas no arquivo JSON."""
    with open(ARQUIVO_DADOS, 'w', encoding='utf-8') as arquivo:
        json.dump(despesas, arquivo, indent=4, ensure_ascii=False)

def adicionar_despesa(despesas):
    print("\n--- Nova Despesa ---")
    descricao = input("Descrição (ex: Café, Aluguel): ")
    try:
        valor = float(input("Valor (ex: 15.50): "))
        
        nova_despesa = {
            "descricao": descricao,
            "valor": valor
        }
        
        despesas.append(nova_despesa)
        salvar_dados(despesas)
        print("✅ Despesa salva com sucesso!")
    except ValueError:
        print("❌ Erro: Por favor, digite um número válido para o valor.")

def listar_despesas(despesas):
    print("\n--- Suas Despesas ---")
    if not despesas:
        print("Nenhuma despesa registrada.")
        return

    total = 0
    print(f"{'ID':<5} {'Descrição':<20} {'Valor':>10}")
    print("-" * 37)
    
    for i, despesa in enumerate(despesas, 1):
        print(f"{i:<5} {despesa['descricao']:<20} R$ {despesa['valor']:>10.2f}")
        total += despesa['valor']
    
    print("-" * 37)
    print(f"{'TOTAL':<26} R$ {total:>10.2f}")

def menu():
    despesas = carregar_dados()
    
    while True:
        print("\n=== EXPENSE TRACKER ===")
        print("1. Adicionar Despesa")
        print("2. Ver Despesas e Total")
        print("3. Sair")
        
        opcao = input("Escolha uma opção: ")
        
        if opcao == '1':
            adicionar_despesa(despesas)
        elif opcao == '2':
            listar_despesas(despesas)
        elif opcao == '3':
            print("Saindo... Até mais!")
            break
        else:
            print("Opção inválida. Tente novamente.")

if __name__ == "__main__":
    menu()