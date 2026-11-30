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
| Tópico 1 | Em implementação |

## Como executar
Em seu terminal, rode o comando:

```bash
python minidb.py
```

![Imagem de um personagem amarelo com o título "papoi" (minion)](images/papoi.jpg)