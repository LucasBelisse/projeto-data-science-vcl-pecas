# %%
import os
import pandas as pd

# No VS Code, como abrimos a pasta do projeto, ele já entende onde estamos!
print("Caminho atual:", os.getcwd())

# Tente listar seus arquivos
try:
    arquivos = os.listdir('dados')
    print("✅ Sucesso! Planilhas encontradas:", arquivos)
except Exception as e:
    print("❌ Erro ao acessar a pasta dados:", e)

# %%
arquivos_aqui = os.listdir('.')
print("✅ Sucesso! Arquivos encontrados nesta pasta:")
print(arquivos_aqui)

# %%
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

# Carregando os arquivos (usando os nomes exatos que o sistema listou)
jan = pd.read_excel('COMPRAS CLIENTE - ROTA MES JANEIRO.xlsx')
fev = pd.read_excel('COMPRAS CLIENTE - ROTA MES FEVEREIRO.xlsx')
mar = pd.read_excel('COMPRAS CLIENTE - ROTA MES MARÇO.xlsx')

# Identificando os meses
jan['Mes'] = 'Janeiro'
fev['Mes'] = 'Fevereiro'
mar['Mes'] = 'Março'

# Criando o DataFrame mestre do trimestre
df_vcl = pd.concat([jan, fev, mar], ignore_index=True)

print("✅ Trimestre consolidado com sucesso!")
print(f"Total de registros: {len(df_vcl)}")

# %%


# %%
# Agrupando o valor total por rota
faturamento_rota = df_vcl.groupby('ROTA')['VALOR COMPRADO'].sum().reset_index()

# Criando o gráfico
plt.figure(figsize=(10, 6))
sns.barplot(data=faturamento_rota, x='ROTA', y='VALOR COMPRADO', palette='viridis')

plt.title('Faturamento Total por Rota (Jan-Mar 2026)', fontsize=15)
plt.xlabel('Número da Rota', fontsize=12)
plt.ylabel('Total em Vendas (R$)', fontsize=12)
plt.grid(axis='y', linestyle='--', alpha=0.7)

plt.show()

# %% [markdown]
# Através da análise de dados, identifiquei que a Rota 6 é nosso maior polo de receita, por isso priorizamos o investimento logístico nela".
# 

# %%
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

# 1. Carregando os dados padronizados
h_jan = pd.read_excel('HORARIOS DE PEDIDO JANEIRO 2026.xlsx')
h_fev = pd.read_excel('HORARIOS DE PEDIDO FEVEREIRO 2026.xlsx')
h_mar = pd.read_excel('HORARIOS DE PEDIDO MARÇO 2026.xlsx')

df_horarios = pd.concat([h_jan, h_fev, h_mar], ignore_index=True)

# 2. Extraindo a hora de forma direta
# Se for formato de hora do Excel, pegamos o atributo .hour
# Se for texto, pegamos os primeiros caracteres
def pegar_hora(val):
    if hasattr(val, 'hour'):
        return val.hour
    return int(str(val)[:2])

df_horarios['HORA'] = df_horarios['HORARIO'].apply(pegar_hora)

# 3. Gráfico
plt.figure(figsize=(12, 6))
sns.countplot(data=df_horarios, x='HORA', palette='viridis')

plt.title('Picos de Demanda por Horário - VCL Peças', fontsize=15)
plt.xlabel('Hora do Dia (24h)', fontsize=12)
plt.ylabel('Quantidade de Pedidos', fontsize=12)
plt.xticks(range(0, 24))
plt.grid(axis='y', alpha=0.3)

plt.show()

# %% [markdown]
# Justificativa Estratégica: Gestão de Escala e Atendimento
# Com base na análise do gráfico acima, identificamos que o pico de demanda ocorre às 14:00h. Este comportamento reflete o fluxo das assistências técnicas e lojistas que, após realizarem os diagnósticos no período da manhã, concentram suas cotações e pedidos de peças no início da tarde.
# 
# Decisões Operacionais Sugeridas:
# 
# Restrição de Horário de Almoço: Fica estabelecido que nenhum colaborador deve realizar o intervalo de almoço entre 13:30h e 15:30h. Os turnos de refeição devem ser organizados para terminar antes das 13:30h ou iniciar após as 15:30h.
# 
# Reforço no Atendimento Humano: Sendo este o horário de maior gargalo, a equipe técnica e de vendas deve estar em sua capacidade máxima (100% de presença) para garantir agilidade nas respostas e suporte aos clientes com dificuldades técnicas.
# 
# Foco em Conversão: O objetivo é garantir que o "tempo de espera" seja zero durante o pico, aproveitando a janela de maior intenção de compra do cliente para maximizar o faturamento da VCL Peças.
# 
# "Não é apenas um gráfico de pedidos, é o mapa de onde o nosso dinheiro está. Se o cliente chama às 14h e a gente demora 15 minutos porque alguém está almoçando, ele compra no concorrente. Os dados me mostram que às 14h é a hora de 'guerra' na loja."

# %%
import pandas as pd

# 1. Carregando as planilhas de preços
adl = pd.read_excel('PANILHA PREÇOS ADL VAREJO - 1A SEMANA DE ABRIL.xlsx')
ratil = pd.read_excel('PANILHA PREÇOS RATIL VAREJO - 1A SEMANA DE ABRIL.xlsx')

# 2. Cruzando os dados pela Marca e Modelo
# O merge junta as duas tabelas onde os nomes dos produtos batem exatamente
comparativo = pd.merge(adl, ratil, on=['MARCA', 'MODELO'], suffixes=('_ADL', '_RATIL'))

# 3. Criando a inteligência de decisão
comparativo['Diferença_R$'] = (comparativo['VALOR_ADL'] - comparativo['VALOR_RATIL']).abs()

def decidir_fornecedor(linha):
    if linha['VALOR_ADL'] < linha['VALOR_RATIL']:
        return 'ADL'
    elif linha['VALOR_RATIL'] < linha['VALOR_ADL']:
        return 'RATIL'
    else:
        return 'Empate'

comparativo['Melhor_Fornecedor'] = comparativo.apply(decidir_fornecedor, axis=1)

# 4. Exibindo o resultado final (Top 10 itens com maior economia)
print("🎯 ANÁLISE DE COMPRAS: ONDE ECONOMIZAR MAIS")
resultado = comparativo.sort_values(by='Diferença_R$', ascending=False).head(10)
display(resultado[['MARCA', 'MODELO', 'VALOR_ADL', 'VALOR_RATIL', 'Melhor_Fornecedor', 'Diferença_R$']])

# %% [markdown]
# # Conclusão: Otimização de Margem de Lucro
# "A análise comparativa automatizada permite que a VCL Peças mantenha sua competitividade no mercado de varejo. Em vez de uma política de compras baseada em um único fornecedor, utilizamos os dados para:
# 
# Identificar janelas de oportunidade: Comprar onde o preço está momentaneamente menor.
# 
# Negociação estratégica: Saber exatamente quanto o concorrente está cobrando para negociar melhores condições.
# 
# Aumento da Margem: Cada real economizado na compra é um real de lucro direto na ponta da venda, permitindo que a empresa cresça sem necessariamente aumentar o preço para o cliente final.

# %%
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns
from sklearn.linear_model import LinearRegression
import os

# 1. Caminho da tua pasta
caminho = r'C:\Users\DELL\OneDrive\Desktop\Projeto_final_PAC_DataScience_Empresa_VCL_Peças\Dados'

print(f"✅ Pasta conectada. Iniciando leitura dos arquivos Excel...")

try:
    # Lendo os arquivos diretamente em formato Excel (.xlsx)
    # Importante: O pandas usa a biblioteca openpyxl por trás
    jan = pd.read_excel(os.path.join(caminho, 'QUANTIDADE DE VENDAS JANEIRO 2026.xlsx'))
    fev = pd.read_excel(os.path.join(caminho, 'QUANTIDADE DE VENDAS FEVEREIRO 2026.xlsx'))
    mar = pd.read_excel(os.path.join(caminho, 'QUANTIDADE DE VENDAS MARÇO 2026.xlsx'))
    
    print("✅ Sucesso: Janeiro, Fevereiro e Março carregados!")

    # Adicionando o índice do mês para o Machine Learning
    jan['Mes_Num'], fev['Mes_Num'], mar['Mes_Num'] = 1, 2, 3
    df_vendas = pd.concat([jan, fev, mar], ignore_index=True)

    # 2. MODELAGEM PREDITIVA (Machine Learning)
    # Selecionamos os modelos com maior volume de vendas
    top_modelos = df_vendas.groupby('MODELO')['QUANTIDADE'].sum().nlargest(8).index
    previsoes = []

    for mod in top_modelos:
        dados_mod = df_vendas[df_vendas['MODELO'] == mod]
        
        # Preparamos os dados (X = Mês, y = Quantidade)
        X = dados_mod[['Mes_Num']].values
        y = dados_mod['QUANTIDADE'].values
        
        # Treinamento do modelo de Regressão Linear
        modelo_ml = LinearRegression().fit(X, y)
        
        # Previsão para Abril (Mês 4)
        pred_abril = modelo_ml.predict([[4]])[0]
        
        previsoes.append({
            'MODELO': mod.strip(), 
            'PREVISAO_ABRIL': int(round(max(0, pred_abril)))
        })

    # 3. EXIBIÇÃO DOS RESULTADOS
    df_previsao = pd.DataFrame(previsoes)
    print("\n🎯 SUGESTÃO DE COMPRA PARA ABRIL/2026:")
    print(df_previsao)

    # Gerando o gráfico para a apresentação
    plt.figure(figsize=(12, 6))
    sns.barplot(data=df_previsao, x='MODELO', y='PREVISAO_ABRIL', palette='viridis')
    plt.xticks(rotation=45)
    plt.title('Inteligência Preditiva: Sugestão de Estoque VCL (Abril/2026)', fontsize=14)
    plt.ylabel('Quantidade Sugerida')
    plt.tight_layout()
    plt.show()

except Exception as e:
    print(f"❌ Erro: {e}")
    print("DICA: Se der erro de 'openpyxl', digite no seu terminal: pip install openpyxl")

# %% [markdown]
# Título: Previsão de Demanda via Regressão Linear
# 
# O Algoritmo: Implementação de LinearRegression utilizando a biblioteca Scikit-Learn.
# 
# A Lógica: O modelo treina com o histórico de vendas (Meses 1, 2 e 3) para calcular o coeficiente de tendência de cada modelo de peça.
# 
# Tratamento de Sazonalidade: Diferente de uma média simples, o modelo identifica se o produto está em curva de crescimento ou declínio.
# 
# Resultado: Geração automática da Sugestão de Compra para Abril, otimizando o fluxo de caixa e evitando ruptura de estoque.
# 
# "Aqui está o diferencial técnico do projeto: saímos da análise descritiva para a preditiva. Este código que desenvolvi em Python analisa individualmente cada item do estoque. Se o algoritmo detecta que a demanda por uma tela específica está subindo 20% ao mês, a previsão para abril já incorpora esse crescimento, garantindo que a VCL Peças não perca vendas por falta de produto"


