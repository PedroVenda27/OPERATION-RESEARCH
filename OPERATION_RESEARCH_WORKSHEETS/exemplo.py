from pulp import LpProblem, LpMinimize, LpVariable, lpSum, value

# --- Dados do problema ---
# Custos de transporte (cij)
costs = [[4, 8, 8],    # Custos do Depósito 1 para Lojas 1, 2 e 3
         [6, 4, 4]]    # Custos do Depósito 2 para Lojas 1, 2 e 3

# Capacidades dos depósitos (si)
supply = [20, 30]

# Demandas das Lojas (dj)
demand = [10, 15, 25]

# Número de depósitos e Lojas
num_deposits = len(supply)
num_stores = len(demand)





# Criar o modelo de minimização
model = LpProblem("Problema_de_Transporte", LpMinimize)

# Variáveis de decisão: x[i][j] é a quantidade transportada do depósito i para Loja j
x = [[LpVariable(f"x_{i}_{j}", lowBound=0, cat="Continuous")
      for j in range(num_stores)] for i in range(num_deposits)]

# --- Função Objetivo ---
model += lpSum(costs[i][j] * x[i][j] for i in range(num_deposits) for j in range(num_stores))

# --- Restrições ---
# 1. Restrições de capacidade (oferta dos depósitos)
for i in range(num_deposits):
    model += lpSum(x[i][j] for j in range(num_stores)) <= supply[i], f"Capacidade_Deposito_{i}"

# 2. Restrições de demanda (necessidade das Lojas)
for j in range(num_stores):
    model += lpSum(x[i][j] for i in range(num_deposits)) == demand[j], f"Demanda_Loja_{j}"


model.solve()

print("Status da Solução:", model.status)
print("Custo Total Mínimo:", value(model.objective))

print("Plano de Transporte:")
for i in range(num_deposits):
    for j in range(num_stores):
        print(f"Quantidade do Depósito {i+1} para a Loja {j+1}: {x[i][j].varValue}")


