# Mapeador Florestal

Aplicação de consola em **Python** para registo e gestão de proprietários florestais e das suas
propriedades, com controlo do estado de limpeza do terreno (Limpa / Não Limpa) e persistência
dos dados em ficheiro **JSON**.

Projeto desenvolvido como prova de avaliação do módulo de Python do curso
**Técnico Especialista em Programação de Sistemas de Informação / Arquitetura de Programação (Nível 5)** — IEFP Braga.

---

## Funcionalidades

### Menu principal

| Opção | Descrição |
|-------|-----------|
| 1 | Criar proprietário (ID automático, contacto único) |
| 2 | Remover proprietário (remove também todas as suas propriedades) |
| 3 | Adicionar propriedade a um proprietário existente |
| 4 | Remover uma propriedade |
| 5 | Alterar o estado da propriedade (Limpa / Não Limpa) |
| 6 | Menu de consultas |
| 0 | Sair (grava o ficheiro antes de terminar) |

### Menu de consultas

| Opção | Descrição |
|-------|-----------|
| 1 | Lista completa de proprietários e propriedades |
| 2 | Lista apenas com os nomes dos proprietários |
| 3 | Área total (m²) por proprietário |
| 4 | Área limpa e não limpa por proprietário |
| 5 | Área total mapeada, limpa e não limpa |
| 6 | Propriedades por limpar, ordenadas por área (decrescente) |

Sempre que uma propriedade é criada ou tem o estado alterado, a **data da última limpeza** é
preenchida automaticamente com a data do sistema. Todas as operações de escrita gravam
imediatamente no ficheiro JSON.

---

## Estrutura dos dados

Cada proprietário é um dicionário; cada propriedade é um tuplo com seis elementos:

```
(código, área_m2, (coordenada_x, coordenada_y), vegetação, estado, data_última_limpeza)
```

Exemplo do ficheiro `listaProprietarios.json`:

```json
[
    {
        "id": 1,
        "nome": "João Pereira",
        "contacto": 912912912,
        "propriedades": [
            [
                1,
                1000,
                [39.066673, -8.756951],
                "Mato",
                "Limpa",
                "23/03/2026"
            ]
        ]
    }
]
```

O ficheiro incluído no repositório traz 7 proprietários e 13 propriedades de exemplo, para
demonstração.

---

## Requisitos

- **Python 3.12 ou superior**

> A versão 3.12 é obrigatória: o código usa f-strings com aspas duplas dentro de aspas duplas
> (por exemplo `f"{proprietario["nome"]}"`), sintaxe só permitida a partir da PEP 701 (Python 3.12).
> Em versões anteriores o programa não arranca.

Não são necessárias bibliotecas externas — apenas os módulos `json`, `datetime` e `os` da
biblioteca padrão.

---

## Como executar

```bash
python 7969198_Leonardo_Braga_Santos_09_Mapeador_Florestal.py
```

Ao arrancar, o programa pede o **caminho completo do ficheiro de dados**, incluindo o nome
do ficheiro:

```
C:/Users/SeuUtilizador/.../listaProprietarios.json
```

Se o ficheiro indicado não existir, o programa começa com uma lista vazia e cria-o ao gravar.

---

## Estrutura do repositório

```
MapeamentoFlorestal/
├── 7969198_Leonardo_Braga_Santos_09_Mapeador_Florestal.py   # aplicação completa
├── listaProprietarios.json                                  # dados de exemplo
├── .gitignore
└── README.md
```

---

## Notas técnicas

- Persistência em JSON com `ensure_ascii=False`, para preservar os acentos.
- A ordenação das propriedades por limpar é feita com **bubble sort** implementado à mão,
  em vez de `sorted()` — requisito do enunciado da prova.
- Entradas numéricas protegidas com `try / except ValueError`.
- Os IDs de proprietário e os códigos de propriedade são gerados a partir do maior valor
  existente, evitando duplicados.

## Melhorias possíveis

- Substituir os tuplos das propriedades por dicionários, para tornar o acesso legível
  (`propriedade["area"]` em vez de `propriedade[1]`).
- Ler o caminho do ficheiro a partir de uma constante ou argumento de linha de comandos,
  em vez de o pedir ao utilizador em cada arranque.
- Validar as coordenadas e a área (valores negativos são atualmente aceites).

---

## Autor

**Leonardo Braga dos Santos (Léo Braga)** — Braga, Portugal
GitHub: [@leobragasantos](https://github.com/leobragasantos)
