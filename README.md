# 📊 Inteligência de Dados, Engenharia e Previsão de Demanda — VCL Peças

Este projeto simula o ciclo completo de um profissional de dados do mercado atual, passando pela extração em bancos de dados relacionais, análise exploratória, otimização de regras de negócio e aplicação de Machine Learning para a tomada de decisões estratégicas.

## 🛠️ Tecnologias Utilizadas
* **SQL (SQLite3)**: Extração, filtragem e agregação de dados operacionais.
* **Python (Pandas, NumPy)**: Ingestão, saneamento, cruzamento e preparação de bases de dados.
* **Matplotlib & Seaborn**: Visualização de dados, análise de gargalos e picos de demanda.
* **Scikit-Learn**: Algoritmo de Regressão Linear para previsão de demanda de estoque.
* **VS Code & Git/GitHub**: Ambiente de desenvolvimento e controle de versão.

## 🎯 Arquitetura do Pipeline & Soluções Desenvolvidas

1. **Extração de Dados via SQL Avançado**
   * Simulação de ambiente produtivo utilizando consultas relacionais complexas.
   * Aplicação de filtros estruturados (`WHERE`, `LIKE`), agrupamentos (`GROUP BY`), filtros em agregados (`HAVING`) e ordenação analítica para consolidar os volumes de vendas.

2. **Business Intelligence & Análise de Gargalos**
   * **Faturamento por Rota**: Mapeamento e identificação dos polos de maior receita operacional para direcionamento logístico.
   * **Picos de Demanda por Horário**: Análise de comportamento do consumidor, identificando gargalos às 14h e fornecendo insumos para decisões de escalas internas.

3. **Inteligência de Compras & Margem de Lucro**
   * Cruzamento automatizado de tabelas de múltiplos fornecedores externos para escolha dinâmica de menor preço, gerando ganho de margem operacional.

4. **Ciência de Dados Preditiva (Machine Learning)**
   * Treinamento de um modelo de **Regressão Linear** para analisar curvas de tendência de vendas individuais.
   * Geração automática de sugestão de compras para o mês subsequente, reduzindo riscos de ruptura de estoque ou capital imobilizado.