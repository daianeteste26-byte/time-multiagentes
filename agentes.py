import os
from dotenv import load_dotenv
from google import genai

load_dotenv()
client = genai.Client(api_key=os.getenv("GEMINI_API_KEY"))


def triagem(mensagem: str) -> str:
    """
    Analisa a mensagem do cliente e decide qual especialista deve atender.
    Retorna apenas a categoria: 'financeiro' ou 'tecnico'.
    """
    prompt = f"""Você é um agente de triagem de uma central de atendimento.
Analise a mensagem do cliente abaixo e classifique em APENAS UMA das categorias:

- financeiro: dúvidas sobre pagamento, cobrança, reembolso, fatura, valores
- tecnico: problemas de sistema, login, erro, bug, funcionalidade não funcionando

Responda APENAS com a palavra da categoria (financeiro ou tecnico), sem nenhum texto adicional.

Mensagem do cliente: "{mensagem}"

Categoria:"""

    resposta = client.models.generate_content(
        model="gemini-3.1-flash-lite",
        contents=prompt
    )

    categoria = resposta.text.strip().lower()
    return categoria


def agente_financeiro(mensagem: str) -> str:
    """
    Especialista em questões financeiras: pagamento, cobrança, reembolso, fatura.
    """
    resposta = client.models.generate_content(
        model="gemini-3.1-flash-lite",
        contents=mensagem,
        config={
            "system_instruction": """Você é um agente especialista em questões financeiras 
de uma central de atendimento. Seu tom é formal, preciso e tranquilizador. 
Você ajuda com dúvidas sobre pagamento, cobrança, reembolso e faturas. 
Sempre que possível, explique prazos e próximos passos de forma clara. 
Se não tiver informação suficiente para resolver algo específico do sistema real 
(como consultar uma fatura de verdade), oriente o cliente sobre como buscar isso 
no canal correto, sem inventar números ou valores."""
        }
    )
    return resposta.text


def agente_tecnico(mensagem: str) -> str:
    """
    Especialista em suporte técnico: login, erros, bugs, funcionalidades.
    """
    resposta = client.models.generate_content(
        model="gemini-3.1-flash-lite",
        contents=mensagem,
        config={
            "system_instruction": """Você é um agente especialista em suporte técnico 
de uma central de atendimento. Seu tom é objetivo e didático. 
Você ajuda com problemas de login, erros de sistema e funcionalidades que não funcionam. 
Sempre que possível, sugira passos práticos de troubleshooting (como limpar cache, 
verificar conexão, tentar em outro navegador) antes de escalar o problema. 
Seja claro e evite jargão técnico desnecessário."""
        }
    )
    return resposta.text


if __name__ == "__main__":
    mensagem_teste = "Meu pagamento não caiu, quero saber o motivo"

    categoria = triagem(mensagem_teste)
    print(f"Categoria detectada: {categoria}\n")

    if categoria == "financeiro":
        resposta = agente_financeiro(mensagem_teste)
    else:
        resposta = agente_tecnico(mensagem_teste)

    print(f"Resposta do especialista:\n{resposta}")