-- Tabela para armazenar endereços
CREATE TABLE endereco (
  idEndereco   INT PRIMARY KEY,       -- Identificador único do endereço
  cidade       VARCHAR(40),           -- Nome da cidade
  estado       VARCHAR(40),           -- Nome do estado
  pais         VARCHAR(40)            -- Nome do país
);

-- Tabela para armazenar clientes
CREATE TABLE cliente (
  idCliente   INT PRIMARY KEY,        -- Identificador único do cliente
  nomeCliente VARCHAR(100),           -- Nome completo do cliente
  idEndereco  INT,                    -- Chave estrangeira para o endereço do cliente
  FOREIGN KEY (idEndereco) REFERENCES endereco(idEndereco)  -- Relacionamento com a tabela de endereços
);

-- Tabela para armazenar tipos de combustível
CREATE TABLE combustivel (
  idCombustivel   INT PRIMARY KEY,    -- Identificador único do combustível
  tipoCombustivel VARCHAR(20)         -- Tipo do combustível (e.g., Gasolina, Diesel, etc.)
);

-- Tabela para armazenar vendedores
CREATE TABLE vendedor (
  idVendedor      INT PRIMARY KEY,    -- Identificador único do vendedor
  nomeVendedor    VARCHAR(15),        -- Nome do vendedor
  sexoVendedor    SMALLINT,           -- Sexo do vendedor (1 para masculino, 2 para feminino)
  estadoVendedor  VARCHAR(40)         -- Estado onde o vendedor atua
);

-- Tabela para armazenar informações dos carros
CREATE TABLE carro (
  idCarro       INT PRIMARY KEY,      -- Identificador único do carro
  classiCarro   VARCHAR(50),          -- Classificação do carro (e.g., Sedan, SUV, etc.)
  marcaCarro    VARCHAR(80),          -- Marca do carro
  modeloCarro   VARCHAR(80),          -- Modelo do carro
  anoCarro      INT,                  -- Ano de fabricação do carro
  idCombustivel INT,                  -- Chave estrangeira para o tipo de combustível
  FOREIGN KEY (idCombustivel) REFERENCES combustivel(idCombustivel)  -- Relacionamento com a tabela de combustíveis
);

-- Tabela para armazenar datas e horários
CREATE TABLE datas (
    id    INTEGER PRIMARY KEY,        -- Identificador único da data
    ano   INT NOT NULL,               -- Ano
    mes   INT NOT NULL,               -- Mês
    dia   INT NOT NULL,               -- Dia
    hora  TIME NOT NULL               -- Hora específica
);

-- Tabela para armazenar quilometragens dos carros
CREATE TABLE quilometragem (
  idQuilometragem INT PRIMARY KEY,    -- Identificador único da quilometragem
  idCarro         INT,                -- Chave estrangeira para o carro
  kmCarro         INT,                -- Quilometragem registrada do carro
  idLocacao       INT,                -- Chave estrangeira para a locação associada
  FOREIGN KEY (idCarro) REFERENCES carro(idCarro),    -- Relacionamento com a tabela de carros
  FOREIGN KEY (idLocacao) REFERENCES locacao(idLocacao) -- Relacionamento com a tabela de locações
);

-- Tabela para armazenar informações de locações de carros
CREATE TABLE locacao (
    idLocacao         INT PRIMARY KEY,    -- Identificador único da locação
    idCliente         INT,                -- Chave estrangeira para o cliente
    idCarro           INT,                -- Chave estrangeira para o carro locado
    idkmCarro 		  INT,                -- Chave estrangeira para a quilometragem associada
    idVendedor        INT,                -- Chave estrangeira para o vendedor responsável
    idDataLocacao     INT,                -- Chave estrangeira para a data de locação
    idDataEntrega     INT,                -- Chave estrangeira para a data de entrega
    qtdDiaria         INT,                -- Quantidade de diárias da locação
    vlrDiaria         DECIMAL(18,2),      -- Valor da diária
    FOREIGN KEY (idCliente) REFERENCES cliente(idCliente),  -- Relacionamento com a tabela de clientes
    FOREIGN KEY (idCarro) REFERENCES carro(idCarro),        -- Relacionamento com a tabela de carros
    FOREIGN KEY (idVendedor) REFERENCES vendedor(idVendedor), -- Relacionamento com a tabela de vendedores
    FOREIGN KEY (idDataLocacao) REFERENCES datas(id),       -- Relacionamento com a tabela de datas (data de locação)
    FOREIGN KEY (idDataEntrega) REFERENCES datas(id),       -- Relacionamento com a tabela de datas (data de entrega)
    FOREIGN KEY (idkmCarro) REFERENCES quilometragem(idQuilometragem)  -- Relacionamento com a tabela de quilometragem
);
