# Função para calcular tempo e custo
def calcular_entrega(distancia, peso, transporte):
    # Define a velocidade e preço por km por kg dependendo do tipo de transporte
    if transporte == "caminhão":
        velocidade = 60          # km/h
        preco_km_kg = 0.25      # preço por km por kg
    elif transporte == "moto":
        velocidade = 90
        preco_km_kg = 0.50
    elif transporte == "drone":
        velocidade = 120
        preco_km_kg = 0.75
    else:
        velocidade = 1          # valor padrão para transporte desconhecido
        preco_km_kg = 0

    # Calcula o tempo e custo usando as fórmulas
    tempo = distancia / velocidade
    custo = distancia * peso * preco_km_kg

    return tempo, custo  # retorna os dois valores para quem chamou essa função

# Função para cadastrar uma entrega
def cadastrar_entrega():
    destino = input("Digite o nome do destino: ")
    # input() permite que o usuário digite uma informação, que fica armazenada em uma variável.
    distancia = float(input("Digite a distância até o destino (em km): "))
    peso = float(input("Digite o peso do pacote (em kg): "))
    # float() converte a entrada do usuário (que é texto) para um número decimal (com casas decimais).
    
    print("\nEscolha o tipo de transporte:")  # \n pula uma linha para deixar o texto mais organizado
    print("1. Caminhão")
    print("2. Moto")
    print("3. Drone")
    opcao = input("Digite o número do tipo de transporte: ")
    # Aqui o usuário escolhe um número para indicar o transporte

    # Define o tipo de transporte de acordo com a opção escolhida
    if opcao == "1":
        transporte = "caminhão"
    elif opcao == "2":
        transporte = "moto"
    elif opcao == "3":
        transporte = "drone"
    else:
        print("Opção inválida!")
        return  # sai da função se a opção não for válida

    # Chama a função para calcular tempo e custo usando os dados fornecidos
    tempo, custo = calcular_entrega(distancia, peso, transporte)

    # Cria um dicionário para guardar todas as informações da entrega em um único lugar
    entrega = {
        "destino": destino,
        "distancia": distancia,
        "peso": peso,
        "transporte": transporte,
        "tempo": round(tempo, 2),   # arredonda para 2 casas decimais para melhor visualização
        "custo": round(custo, 2)
    }

    entregas.append(entrega)  # adiciona essa entrega na lista de entregas (no final dela)
    print("\nEntrega cadastrada com sucesso!")
entregas = []
# Função para listar todas as entregas cadastradas
def listar_entregas():

    if len(entregas) == 0:  # verifica se a lista está vazia (sem entregas)
        print("\nNenhuma entrega cadastrada ainda.")
    else:
        print("\nEntregas cadastradas:")
        # Percorre todas as entregas usando um loop
        for i in range(len(entregas)):
            print(f"\nEntrega {i + 1}:")  # mostra o número da entrega (começando de 1)
            print("Destino:", entregas[i]["destino"])
            print("Distância:", entregas[i]["distancia"], "km")
            print("Peso:", entregas[i]["peso"], "kg")
            print("Transporte:", entregas[i]["transporte"])
            print("Tempo estimado:", entregas[i]["tempo"], "horas")
            print("Custo:", "R$", entregas[i]["custo"])
            # entregas[i] pega a entrega na posição i da lista, que é um dicionário com as informações

# Loop principal que mantém o programa rodando até o usuário escolher sair
opcao = ""

while opcao != "3":
    print("\n====== Simulador de Entregas ======")
    print("1. Cadastrar entrega")
    print("2. Listar entregas")
    print("3. Sair")
    opcao = input("Escolha uma opção: ")

    if opcao == "1":
        cadastrar_entrega()
    elif opcao == "2":
        listar_entregas()
    elif opcao == "3":
        print("Saindo do programa. Até mais!")
    else:
        print("Opção inválida.")