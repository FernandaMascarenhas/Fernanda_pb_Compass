-- Tabela de Dimensão de Clientes
CREATE TABLE dim_cliente (
  idCliente       INT PRIMARY KEY,     -- Identificador único do cliente
  nomeCliente     VARCHAR(100),        -- Nome completo do cliente
  cidade          VARCHAR(40),         -- Nome da cidade
  estado          VARCHAR(40),         -- Nome do estado
  pais            VARCHAR(40)          -- Nome do país
);

-- Tabela de Dimensão de Carros
CREATE TABLE dim_carro (
  idCarro         INT PRIMARY KEY,     -- Identificador único do carro
  classiCarro     VARCHAR(50),         -- Classificação do carro (e.g., Sedan, SUV, etc.)
  marcaCarro      VARCHAR(80),         -- Marca do carro
  modeloCarro     VARCHAR(80),         -- Modelo do carro
  anoCarro        INT,                 -- Ano de fabricação do carro
  tipoCombustivel VARCHAR(20)          -- Tipo do combustível (e.g., Gasolina, Diesel, etc.)
);

-- Tabela de Dimensão de Vendedores
CREATE TABLE dim_vendedor (
  idVendedor      INT PRIMARY KEY,     -- Identificador único do vendedor
  nomeVendedor    VARCHAR(15),         -- Nome do vendedor
  sexoVendedor    SMALLINT,            -- Sexo do vendedor (1 para masculino, 2 para feminino)
  estadoVendedor  VARCHAR(40)          -- Estado onde o vendedor atua
);

-- Tabela de Dimensão de Datas
CREATE TABLE dim_data (
  idData          INT PRIMARY KEY,     -- Identificador único da data
  ano             INT NOT NULL,        -- Ano
  mes             INT NOT NULL,        -- Mês
  dia             INT NOT NULL,        -- Dia
  hora            TIME NOT NULL        -- Hora específica
);

-- Tabela de Fatos de Locações
CREATE TABLE fato_locacao (
  idLocacao       INT PRIMARY KEY,     -- Identificador único da locação
  idCliente       INT,                 -- Chave estrangeira para o cliente
  idCarro         INT,                 -- Chave estrangeira para o carro locado
  kmAtualCarro    INT,                 -- Quilometragem registrada do carro na locação
  idVendedor      INT,                 -- Chave estrangeira para o vendedor responsável
  idDataLocacao   INT,                 -- Chave estrangeira para a data de locação
  idDataEntrega   INT,                 -- Chave estrangeira para a data de entrega
  qtdDiaria       INT,                 -- Quantidade de diárias da locação
  vlrDiaria       DECIMAL(18,2),       -- Valor da diária
  FOREIGN KEY (idCliente) REFERENCES dim_cliente(idCliente), -- Relacionamento com a tabela de clientes
  FOREIGN KEY (idCarro) REFERENCES dim_carro(idCarro),       -- Relacionamento com a tabela de carros
  FOREIGN KEY (idVendedor) REFERENCES dim_vendedor(idVendedor), -- Relacionamento com a tabela de vendedores
  FOREIGN KEY (idDataLocacao) REFERENCES dim_data(idData),   -- Relacionamento com a tabela de datas (data de locação)
  FOREIGN KEY (idDataEntrega) REFERENCES dim_data(idData)    -- Relacionamento com a tabela de datas (data de entrega)
);
