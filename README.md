# Disparador de Mensagens do Supabase para Z-API

Este é um script em Python que lê contatos de uma tabela no Supabase e envia uma mensagem personalizada ("Olá, <nome_contato> tudo bem com você?") para até 3 números utilizando a Z-API.

![](./.gitassets/capa.png)

## Tecnologias Utilizadas
- **Python**
- **Supabase** (Banco de dados e API)
- **Z-API** (API não-oficial de WhatsApp)
- **python-dotenv** (Gerenciamento de variáveis de ambiente)

## Como Funciona

O script conecta ao seu banco de dados Supabase, busca até 3 contatos na tabela `contatos` e dispara uma requisição HTTP para o endpoint `/send-text` da Z-API para cada contato, com logging nativo para facilitar a visualização no terminal.

## Setup da Tabela no Supabase

Você deve criar uma tabela no seu projeto Supabase chamada `contatos` com as seguintes colunas:
- `id` (uuid ou int, chave primária)
- `nome` (text, o nome do contato)
- `telefone` (text, o telefone do contato contendo o código do país, DDD e número. Ex: `5511999999999`)

## Como Rodar Localmente

1. **Clone o repositório:**
   ```bash
   git clone https://github.com/AlonsoRafael/disparador-de-mensagens-do-supabase-para-zapi.git
   cd disparador-de-mensagens-do-supabase-para-zapi
   ```

2. **Crie e ative um ambiente virtual (opcional, mas recomendado):**
   ```bash
   python -m venv venv
   # No Windows:
   venv\Scripts\activate
   # No Linux/Mac:
   source venv/bin/activate
   ```

3. **Instale as dependências:**
   ```bash
   pip install -r requirements.txt
   ```

4. **Configure as Variáveis de Ambiente:**
   - Crie um arquivo chamado `.env` na raiz do projeto.
   - Copie o conteúdo de `.env.example` para o `.env`.
   - Preencha com as suas credenciais reais do Supabase e Z-API:
     ```env
     SUPABASE_URL=https://sua-url.supabase.co
     SUPABASE_KEY=sua-chave-anon-public-aqui
     ZAPI_INSTANCE_ID=seu-instance-id-aqui
     ZAPI_TOKEN=seu-token-aqui
     ZAPI_CLIENT_TOKEN=seu-client-token-aqui-se-necessario
     ```

5. **Execute o script:**
   ```bash
   python main.py
   ```

## Boas Práticas Implementadas
- **Clean Code:** Nomenclatura descritiva de variáveis e funções (em português). Separação de responsabilidades em funções menores.
- **Tratamento de Erros:** Blocos `try/except` envolvendo as comunicações externas (Supabase e Z-API) para evitar o travamento inesperado do script.
- **Logs Nativos:** Utilização do módulo `logging` para feedback rico de informações e erros no terminal.
- **Segurança (.env):** As chaves sensíveis são passadas apenas via variáveis de ambiente, não expostas no código fonte.