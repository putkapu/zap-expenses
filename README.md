# zap-expenses

Processador de gastos extraídos de conversas do WhatsApp para controle financeiro pessoal.

## Como funciona

O script lê um arquivo de exportação do WhatsApp e extrai informações de gastos no formato:

```
[DD/MM/AAAA, HH:MM:SS] Ruan: 25,90 Café padaria alimentação
```

Formato esperado da mensagem:
- **Preço**: primeiro valor (usa vírgula como decimal)
- **Produto**: descrição do item
- **Categoria**: última palavra da mensagem

## Setup

```bash
# Criar ambiente virtual
python -m venv venv
source venv/bin/activate  # Linux/Mac
# venv\Scripts\activate   # Windows

# Instalar dependências
pip install -r requirements.txt
```

## Uso

1. Exporte a conversa do WhatsApp (sem mídia)
2. Salve o arquivo em `data/_chat.txt`
3. Execute:

```bash
python main.py
```

## Estrutura

```
zap-expenses/
├── data/
│   └── _chat.txt      # Arquivo exportado do WhatsApp
├── main.py            # Script principal
├── requirements.txt
└── README.md
```

## Exportar para Excel

Descomente a linha no `main.py` ou adicione ao final da função `main()`:

```python
export_to_excel(df, "data/expenses.xlsx")
```

