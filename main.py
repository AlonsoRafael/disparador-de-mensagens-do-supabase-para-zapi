import os
import logging
import requests
from dotenv import load_dotenv
from supabase import create_client, Client

# Configuração de logs para exibição no console
logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s - %(levelname)s - %(message)s"
)
logger = logging.getLogger("Disparador")

def carregar_variaveis():
    """Carrega as variáveis de ambiente do arquivo .env."""
    load_dotenv()
    url_supabase = os.getenv("SUPABASE_URL")
    chave_supabase = os.getenv("SUPABASE_KEY")
    id_instancia_zapi = os.getenv("ZAPI_INSTANCE_ID")
    token_zapi = os.getenv("ZAPI_TOKEN")
    token_cliente_zapi = os.getenv("ZAPI_CLIENT_TOKEN") # Opcional dependendo da api

    if not all([url_supabase, chave_supabase, id_instancia_zapi, token_zapi]):
        logger.error("Variáveis de ambiente incompletas. Verifique seu arquivo .env com base no .env.example.")
        exit(1)

    return url_supabase, chave_supabase, id_instancia_zapi, token_zapi, token_cliente_zapi

def buscar_contatos(url_supabase: str, chave_supabase: str):
    """Conecta no Supabase e busca até 3 contatos cadastrados."""
    try:
        cliente_supabase: Client = create_client(url_supabase, chave_supabase)
        # Busca até 3 registros na tabela 'contatos'
        resposta = cliente_supabase.table("contatos").select("*").limit(3).execute()
        contatos = resposta.data
        return contatos
    except Exception as erro:
        logger.error(f"Erro ao buscar contatos no Supabase: {erro}")
        return []

def enviar_mensagem(telefone: str, nome: str, id_instancia: str, token: str, token_cliente: str):
    """Envia a mensagem para o número especificado via Z-API."""
    mensagem = f"Olá, {nome} tudo bem com você?"
    url_zapi = f"https://api.z-api.io/instances/{id_instancia}/token/{token}/send-text"
    
    cabecalhos = {}
    if token_cliente:
        cabecalhos["Client-Token"] = token_cliente

    corpo_requisicao = {
        "phone": telefone, # O número deve estar com o código do país, ex: 5511999999999
        "message": mensagem
    }

    try:
        logger.info(f"Enviando mensagem para {nome} ({telefone})...")
        resposta = requests.post(url_zapi, headers=cabecalhos, json=corpo_requisicao)
        
        # A Z-API costuma retornar 200 para sucesso
        if resposta.status_code == 200:
            logger.info(f"Mensagem enviada com sucesso para {nome}!")
        else:
            logger.error(f"Falha ao enviar mensagem para {nome}. Código HTTP: {resposta.status_code}. Detalhes: {resposta.text}")
    except Exception as erro:
        logger.error(f"Erro na requisição HTTP para a Z-API: {erro}")

def principal():
    """Fluxo principal de execução do script."""
    logger.info("Iniciando disparador de mensagens...")
    
    url_supabase, chave_supabase, id_instancia_zapi, token_zapi, token_cliente_zapi = carregar_variaveis()

    contatos = buscar_contatos(url_supabase, chave_supabase)

    if not contatos:
        logger.info("Nenhum contato encontrado no Supabase para realizar o envio.")
        return

    logger.info(f"Foram encontrados {len(contatos)} contatos. Iniciando envios...")

    for contato in contatos:
        nome_contato = contato.get("nome")
        telefone_contato = contato.get("telefone")

        # Validação simples para evitar envio caso os dados estejam incompletos no banco
        if not nome_contato or not telefone_contato:
            logger.warning(f"Contato inválido ou incompleto encontrado (Dados: {contato}). Pulando...")
            continue

        enviar_mensagem(telefone_contato, nome_contato, id_instancia_zapi, token_zapi, token_cliente_zapi)

    logger.info("Processo de envio finalizado.")

if __name__ == "__main__":
    principal()
