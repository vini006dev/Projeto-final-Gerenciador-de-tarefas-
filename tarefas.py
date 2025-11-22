import json
from datetime import datetime, timedelta

TAREFAS = []
CONTROLE_ID = 1
ARQUIVO_JSON = "tarefas.json"

PRIORIDADES_VALIDAS = ["urgente", "alta", "media", "baixa"]
ORIGENS_VALIDAS = ["email", "telefone", "chamado"]
STATUS_VALIDOS = ["pendente", "fazendo", "concluída", "arquivado", "excluída"]


def salvar_json():
    """Salva a lista de tarefas no arquivo JSON."""
    global TAREFAS
    with open(ARQUIVO_JSON, "w", encoding="utf-8") as f:
        json.dump(TAREFAS, f, indent=4, ensure_ascii=False)


def carregar_json():
    """Carrega tarefas do arquivo JSON, se existir."""
    global TAREFAS, CONTROLE_ID
    try:
        with open(ARQUIVO_JSON, "r", encoding="utf-8") as f:
            TAREFAS = json.load(f)
        if TAREFAS:
            CONTROLE_ID = max(t["id"] for t in TAREFAS) + 1
    except FileNotFoundError:
        salvar_json()


def validar_opcao(mensagem, opcoes):
    """Valida texto digitado conforme lista de opções permitidas."""
    while True:
        valor = input(mensagem).lower().strip()
        if valor in opcoes:
            return valor
        print(f"Valor inválido! Opções: {opcoes}")


def buscar_tarefa_por_id(tid):
    """Retorna uma tarefa pelo ID."""
    for t in TAREFAS:
        if t["id"] == tid:
            return t
    return None


def criar_tarefa():
    """Cria uma nova tarefa solicitando informações ao usuário."""
    global CONTROLE_ID, TAREFAS
    print("Executando a função criar_tarefa")

    titulo = input("Título da tarefa: ").strip()
    descricao = input("Descrição da tarefa: ").strip()
    prioridade = validar_opcao("Prioridade (urgente/alta/media/baixa): ", PRIORIDADES_VALIDAS)
    origem = validar_opcao("Origem (email/telefone/chamado): ", ORIGENS_VALIDAS)

    nova_tarefa = {
        "id": CONTROLE_ID,
        "titulo": titulo,
        "descricao": descricao,
        "prioridade": prioridade,
        "status": "pendente",
        "origem": origem,
        "data_criacao": datetime.now().isoformat(),
        "data_conclusao": None
    }

    TAREFAS.append(nova_tarefa)
    CONTROLE_ID += 1
    salvar_json()

    print("Tarefa criada com sucesso!")


def verificar_urgencia():
    """Seleciona a próxima tarefa por prioridade e atualiza o status para 'fazendo'."""
    print("Executando a função verificar_urgencia")

    for prioridade in ["urgente", "alta", "media", "baixa"]:
        for tarefa in TAREFAS:
            if tarefa["prioridade"] == prioridade and tarefa["status"] == "pendente":
                tarefa["status"] = "fazendo"
                salvar_json()
                print("\n=== TAREFA SELECIONADA ===")
                exibir_tarefa(tarefa)
                return
    print("Nenhuma tarefa pendente encontrada.")


def atualizar_prioridade():
    """Altera a prioridade de uma tarefa existente."""
    print("Executando a função atualizar_prioridade")

    try:
        tid = int(input("Informe o ID da tarefa: "))
    except:
        print("ID inválido!")
        return

    tarefa = buscar_tarefa_por_id(tid)
    if not tarefa:
        print("Tarefa não encontrada!")
        return

    nova_prioridade = validar_opcao("Nova prioridade (urgente/alta/media/baixa): ", PRIORIDADES_VALIDAS)
    tarefa["prioridade"] = nova_prioridade
    salvar_json()

    print("Prioridade atualizada com sucesso!")


def concluir_tarefa():
    """Finaliza uma tarefa e registra a data de conclusão."""
    print("Executando a função concluir_tarefa")

    try:
        tid = int(input("Informe o ID da tarefa: "))
    except:
        print("ID inválido!")
        return

    tarefa = buscar_tarefa_por_id(tid)
    if not tarefa:
        print("Tarefa não encontrada!")
        return

    tarefa["status"] = "concluída"
    tarefa["data_conclusao"] = datetime.now().isoformat()
    salvar_json()

    print("Tarefa concluída!")


def arquivar_tarefas():
    """Arquiva tarefas concluídas há mais de 7 dias."""
    print("Executando a função arquivar_tarefas")

    agora = datetime.now()
    modificou = False

    for tarefa in TAREFAS:
        if tarefa["status"] == "concluída":
            data_conc = datetime.fromisoformat(tarefa["data_conclusao"])
            if agora - data_conc > timedelta(days=7):
                tarefa["status"] = "arquivado"
                modificou = True

    if modificou:
        salvar_json()
        print("Tarefas arquivadas!")
    else:
        print("Nenhuma tarefa para arquivar.")


def excluir_tarefa():
    """Exclusão lógica: altera o status para 'excluída'."""
    print("Executando a função excluir_tarefa")

    try:
        tid = int(input("Informe o ID da tarefa: "))
    except:
        print("ID inválido!")
        return

    tarefa = buscar_tarefa_por_id(tid)
    if not tarefa:
        print("Tarefa não encontrada!")
        return

    tarefa["status"] = "excluída"
    salvar_json()

    print("Tarefa excluída logicamente!")


def exibir_tarefa(tarefa):
    """Exibe todas as informações de uma tarefa."""
    tempo_execucao = ""
    if tarefa["status"] == "concluída" and tarefa["data_conclusao"]:
        inicio = datetime.fromisoformat(tarefa["data_criacao"])
        fim = datetime.fromisoformat(tarefa["data_conclusao"])
        tempo_execucao = f"Tempo de execução: {fim - inicio}"

    print(f"""
ID: {tarefa['id']}
Título: {tarefa['titulo']}
Descrição: {tarefa['descricao']}
Prioridade: {tarefa['prioridade']}
Status: {tarefa['status']}
Origem: {tarefa['origem']}
Criada em: {tarefa['data_criacao']}
Concluída em: {tarefa['data_conclusao']}
{tempo_execucao}
    """)


def relatorio_completo():
    """Exibe todas as tarefas."""
    print("Executando a função relatorio_completo")
    for tarefa in TAREFAS:
        exibir_tarefa(tarefa)


def relatorio_arquivados():
    """Mostra apenas tarefas arquivadas."""
    print("Executando a função relatorio_arquivados")
    for tarefa in TAREFAS:
        if tarefa["status"] == "arquivado":
            exibir_tarefa(tarefa)


def menu():
    carregar_json()

    while True:
        print("""
========= GERENCIADOR DE TAREFAS =========
1 - Criar tarefa
2 - Verificar tarefa por urgência
3 - Atualizar prioridade
4 - Concluir tarefa
5 - Arquivar tarefas antigas
6 - Excluir tarefa
7 - Relatório completo
8 - Relatório de arquivados
0 - Sair
        """)

        try:
            opcao = int(input("Escolha: "))
        except:
            print("Opção inválida!")
            continue

        if opcao == 1:
            criar_tarefa()
        elif opcao == 2:
            verificar_urgencia()
        elif opcao == 3:
            atualizar_prioridade()
        elif opcao == 4:
            concluir_tarefa()
        elif opcao == 5:
            arquivar_tarefas()
        elif opcao == 6:
            excluir_tarefa()
        elif opcao == 7:
            relatorio_completo()
        elif opcao == 8:
            relatorio_arquivados()
        elif opcao == 0:
            print("Encerrando o sistema...")
            break
        else:
            print("Opção inexistente!")


menu()
