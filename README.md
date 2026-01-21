# Bloco de Tarefas

Um gerenciador simples de lista de tarefas (to-do list) em linha de comando, feito em **Python puro**.  
Salva as tarefas automaticamente em um arquivo JSON para persistência entre execuções.

![Demonstração](/screenshots/bloquinho_em_acao.png)  

---

## Funcionalidades

- Adicionar novas tarefas
- Listar todas as tarefas com status (pendente ou concluída)
- Marcar tarefa como concluída
- Deletar tarefa
- Carregar e salvar automaticamente no arquivo `tasks.json`

---

## Requisitos

- Python 3.6 ou superior
- Nenhuma biblioteca externa (usa apenas `json` da biblioteca padrão)

---

## Instalação

1. Clone o repositório:

```bash
git clone https://github.com/henryoriondev/Bloquinho_de_Tarefas_Python.git
cd Bloquinho_de_Tarefas_Python
```

2. (Opcional) Crie um ambiente virtual:

```bash
python -m venv venv
source venv/bin/activate   # Linux/Mac
venv\Scripts\activate      # Windows
```

3. Execute o programa:

```bash
python Bloquinho_de_Tarefas.py
```

Ou, se renomear o arquivo:

```bash
python main.py
```

---

## Como usar

Ao executar, você verá o menu:

```text
------------------------------
BLOQUINHO DE TAREFAS
------------------------------
1. Adicionar Tarefa
2. Listar Tarefas
3. Concluir Tarefa (Check)
4. Deletar Tarefa
0. Sair e Salvar
```

### Instruções

- Digite o número da opção desejada
- Para concluir ou deletar, use o número da tarefa mostrado na listagem (começa em 0)

### Exemplo de fluxo

1. Adicionar → "Estudar Python"
2. Listar → aparece como [PENDENTE]
3. Concluir → digita 0 → vira [CONCLUÍDA]
4. Sair → salva tudo no `tasks.json`

---

## Estrutura do arquivo `tasks.json`

```json
[
    {
        "tarefa": "Comprar pão",
        "status": "pendente"
    },
    {
        "tarefa": "Fazer exercício",
        "status": "concluida"
    }
]
```

---

## Estrutura do Código

- `carregar_tarefas()` → Lê o JSON ou retorna lista vazia
- `salvar_tarefas(tarefas)` → Salva com indentação formatada
- `gerenciador()` → Loop principal com menu interativo

---

## Contribuindo

Contribuições são bem-vindas! Algumas ideias:

- Adicionar data de criação e prazo
- Editar tarefas existentes
- Categorias ou prioridades
- Cores no terminal (`colorama`)
- Busca e filtro
- Exportar para CSV

### Como contribuir

```bash
# Fork o projeto
git checkout -b feature/nova-funcionalidade
git commit -m "Adiciona nova funcionalidade"
git push origin feature/nova-funcionalidade
```

Depois, abra um **Pull Request**.

---

## Licença

MIT License  
Este projeto está sob a **Licença MIT** — veja o arquivo [LICENSE](LICENSE) para detalhes completos.

---

Henry - Itatiaia, Rio de Janeiro
Desenvolvedor Python |  © Henry, 2026
