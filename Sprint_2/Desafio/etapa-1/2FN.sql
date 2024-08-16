-- Criação da tabela cliente para armazenar informações dos clientes
CREATE TABLE cliente (
  idCliente     INT PRIMARY KEY,         -- Identificador único do cliente
  nomeCliente   VARCHAR(100),            -- Nome do cliente
  cidadeCliente VARCHAR(40),             -- Cidade do cliente
  estadoCliente VARCHAR(40),             -- Estado do cliente
  paisCliente   VARCHAR(40)              -- País do cliente
);

-- Criação da tabela carro para armazenar informações dos carros
CREATE TABLE carro (
  idCarro         INT PRIMARY KEY,       -- Identificador único do carro
  kmCarro         INT,                   -- Quilometragem do carro
  classiCarro     VARCHAR(50),          -- Classificação do carro (ex: sedan, SUV)
  marcaCarro      VARCHAR(80),          -- Marca do carro
  modeloCarro     VARCHAR(80),          -- Modelo do carro
  anoCarro        INT,                   -- Ano de fabricação do carro
  idCombustivel   INT,                   -- Identificador do tipo de combustível (referencia uma tabela externa se necessário)
  tipoCombustivel VARCHAR(20)           -- Tipo de combustível do carro (ex: gasolina, diesel)
);

-- Criação da tabela vendedor para armazenar informações dos vendedores
CREATE TABLE vendedor (
  idVendedor      INT PRIMARY KEY,       -- Identificador único do vendedor
  nomeVendedor    VARCHAR(15),           -- Nome do vendedor
  sexoVendedor    SMALLINT,              -- Sexo do vendedor (ex: 1 para masculino, 2 para feminino)
  estadoVendedor  VARCHAR(40)            -- Estado onde o vendedor está localizado
);

-- Criação da tabela locacao para armazenar informações sobre as locações de carros
CREATE TABLE locacao (
  idLocacao   INT PRIMARY KEY,          -- Identificador único da locação
  idCliente   INT,                      -- Identificador do cliente que fez a locação
  idCarro     INT,                      -- Identificador do carro alugado
  idVendedor  INT,                      -- Identificador do vendedor que realizou a locação
  dataLocacao DATETIME,                -- Data e hora de início da locação
  horaLocacao TIME,                    -- Hora específica de início da locação
  qtdDiaria   INT,                     -- Quantidade de diárias da locação
  vlrDiaria   DECIMAL(18,2),           -- Valor da diária da locação
  dataEntrega DATE,                    -- Data em que o carro foi devolvido
  horaEntrega TIME,                    -- Hora em que o carro foi devolvido
  -- Definição das chaves estrangeiras para referenciar as tabelas cliente, carro e vendedor
  FOREIGN KEY (idCliente) REFERENCES cliente(idCliente),
  FOREIGN KEY (idCarro) REFERENCES carro(idCarro),
  FOREIGN KEY (idVendedor) REFERENCES vendedor(idVendedor)
);
