# Projeto de Banco de Dados II - Papoidb

## Informações gerais

É projeto da disciplina de Banco de Dados II, ofertada pela Faculdade de Computação da UFPA, ministrada em 2026.4 pelo Prof. Dr. Gustavo Pinto. O objetivo da disciplina é construir um minidb em que se pode executar um `SELECT` com `WHERE`, de ponta a ponta (do parser ao disco), compreendendo a arquitetura interna de um SGBD. Devido ao escopo do semestre, o projeto foi focado em entregar o **Mínimo Viável (M1 a M4)** funcional, além da implementação de um tópico da Parte 2 (Trabalho Final).


### Autores

<table>
  <tr>
    <td align="center">
      <a href="https://github.com/msiqueiras" title="Perfil de Maria Siqueira no GitHub"><img src="https://github.com/msiqueiras.png" width="100px;" alt="Foto de Maria Siqueira no GitHub"/><br /><sub><b>Maria Siqueira 202511140013</b></sub></a>
    </td>
    <td align="center">
      <a href="https://github.com/joao-maia06" title="Perfil de João Vitor no GitHub"><img src="https://github.com/joao-maia06.png" width="100px;" alt="Foto de João Vitor no GitHub"/><br /><sub><b>João Vitor 202511140030</b></sub></a>
    </td>
  </tr>
</table>

## Organização do projeto

O projeto está sendo desenvolvido em módulos ordenados, contendo um tema cada um.

* M1: Página e arquivo de dados
* M2: Cache de páginas (Buffer Pool)
* M3: Árvore B+, busca e inserção
* M4: Tokenizador, Parser e Catálogo

### Trabalho Final (Parte 2)
Tópico 1 - Executor e filtro: Implementação de `WHERE` simples no executor.

A construção é baseada na linguagem **Python**, utilizando a bibliotecas `struct`/`bytearray` para manipulação binária e `poetry` para gerenciamento de dependências. O repositório contém um arquivo [NOTES.md](NOTES.md) documentando as decisões de projeto e aprendizados de cada módulo.

## Estrura do projeto

```
.
├── .gitignore
├── NOTES.md
├── poetry.lock
├── pyproject.toml
├── README.md
├── minidb.py  #arquivo principal para rodar o projeto
|
├── images/
│   └── papoi.jpg
|
├── src/
│   ├── FileManager.py
│   ├── Page.py
│   ├── BufferPool.py
│   └── ...
|
├── playground/ #onde testes de funcionalidade e de entendimento são feitos
│   ├── knowledge_tests.ipynb
│   └── ...
│
└── tests/ #onde testes de aceitação e de integração são feitos
    ├── m1_testes.ipynb
    ├── m2_testes.ipynb
    └── ...
```

## Status de implementação

| Módulo | Status |
| :--- | :---:     |
| 1 | Implementado |
| 2 | Implementado |
| 3 | Implementado |
| 4 | Implementado |
| Tópico 1 | Implementado |

## Como executar
Em seu terminal, rode o comando:

```bash
python minidb.py
```

## Comandos SQL Suportados

O `minidb` suporta um subconjunto da linguagem SQL, focado nas operações de definição e manipulação de dados (DDL e DML).

### 1. Criação de Tabelas (`CREATE TABLE`)

Cria uma nova tabela no banco de dados.

```sql
CREATE TABLE nome_da_tabela (
    coluna1 TIPO,
    coluna2 TIPO,
    ...
);
```

**Tipos suportados:**
- `INT` (4 bytes);
- `CHAR(n)` (n bytes).

**Exemplo:**

```sql
CREATE TABLE alunos (
    id INT,
    nome CHAR(20)
);
```

### 2. Inserção de Dados (`INSERT`)

Insere um novo registro na tabela. A primeira coluna é tratada como chave primária (índice B+).

```sql
INSERT INTO nome_da_tabela VALUES (valor1, valor2, ...);
```

**Exemplo:**

```sql
INSERT INTO alunos VALUES (1, 'Gabriela');
```

**Nota:** O `minidb` **não permite** a inserção de chaves duplicadas. A tentativa retorna um erro.

### 3. Consulta de Dados (`SELECT`)

Retorna os registros da tabela.

**a) Com filtro (`WHERE`):** Usa a Árvore B+ (IndexScan) para busca direta.

```sql
SELECT * FROM nome_da_tabela WHERE coluna = valor;
```

**Exemplo:**

```sql
SELECT * FROM alunos WHERE id = 1;
```

**b) Sem filtro:** Usa a varredura sequencial (SequentialScan) para ler todos os registros da página.

```sql
SELECT * FROM nome_da_tabela;
```

---

## Limitações do MVP

Para esta entrega, o `minidb` possui as seguintes limitações conhecidas:

- **Tamanho do Registro:** O M1 (`Page`) suporta registros de **8 bytes fixos**. Nomes maiores que 4 bytes são truncados (ex: "Gabriela" vira "Gabr").
- **Uma Página por Tabela:** O `SequentialScan` lê apenas a primeira página da tabela. Tabelas com mais de 510 registros não serão lidas completamente.
- **Sem `UPDATE` ou `DELETE`:** O foco do módulo foi `CREATE`, `INSERT` e `SELECT`.
- **Sem Junções (`JOIN`) ou Ordenação (`ORDER BY`):** O escopo do parser foi simplificado para as operações básicas.

![Imagem de um personagem amarelo com o título "papoi" (minion)](images/papoi.jpg)
