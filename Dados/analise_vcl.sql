-- 1. Criar a estrutura de inteligência de estoque
CREATE TABLE IF NOT EXISTS Estoque_VCL (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    produto TEXT,
    marca TEXT,
    quantidade INTEGER,
    preco_venda REAL
);

-- 2. Popular com dados estratégicos
INSERT INTO Estoque_VCL (produto, marca, quantidade, preco_venda) VALUES 
('Tela iPhone 13 Pro Max', 'Apple', 15, 890.00),
('Bateria iPhone 11', 'Apple', 40, 120.00),
('Tela Samsung S23 Ultra', 'Samsung', 10, 950.00),
('Conector de Carga Moto G60', 'Motorola', 100, 15.00);

-- 3. QUERY ESTRATÉGICA
-- Calcula o valor total investido e destaca itens com baixo estoque
SELECT 
    produto,
    quantidade,
    'R$ ' || (quantidade * preco_venda) AS capital_imobilizado,
    CASE 
        WHEN quantidade < 20 THEN 'REPOSIÇÃO IMEDIATA'
        ELSE 'ESTOQUE OK'
    END AS status_logistico
FROM Estoque_VCL
ORDER BY quantidade ASC;