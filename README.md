# 🎧 Time — Central de Atendimento com Agentes de IA

Um sistema que recebe uma dúvida ou problema e direciona automaticamente para o agente especialista certo — sem menus, sem escolher categoria manualmente.

![Status](https://img.shields.io/badge/status-funcionando-brightgreen)

## O que ele faz

Você descreve seu problema em linguagem natural, e o sistema:

1. Analisa a mensagem com um **agente de triagem**
2. Decide automaticamente qual especialista deve responder
3. Aciona esse especialista, que responde com seu próprio tom e foco

| Você escreve | Quem responde |
|---|---|
| "Meu pagamento não caiu" | 💰 Agente Financeiro |
| "Não consigo fazer login" | 🛠️ Agente Suporte Técnico |

## Como funciona (arquitetura multiagente)

Diferente de um chatbot único tentando responder tudo, esse projeto usa **vários agentes especializados**, cada um com uma instrução de comportamento própria (tom, foco, regras).

Cada agente é o mesmo modelo de IA (Gemini), mas configurado com uma **instrução de sistema diferente** — é isso que muda completamente o comportamento e o "estilo" de cada um, sem precisar de modelos separados.

## Tecnologias usadas

- **Python** — orquestração entre os agentes
- **Gemini API** — motor de IA por trás de cada agente
- **Streamlit** — interface de chat, mostrando qual agente atendeu cada mensagem

## Rodando localmente

```bash
git clone https://github.com/daianeteste26-byte/time-multiagentes.git
cd time-multiagentes
python -m venv venv
venv\Scripts\activate       # Windows
python -m pip install -r requirements.txt
```

Crie um arquivo `.env` na raiz com:
GEMINI_API_KEY=sua_chave_aqui

Rode com:
```bash
streamlit run app.py
```

## Decisões técnicas

- **Triagem separada dos especialistas**: a classificação é feita por uma chamada de IA dedicada, antes de acionar o especialista — isso mantém cada agente focado numa única responsabilidade, facilitando adicionar novos especialistas no futuro (ex: Vendas, RH).
- **Fallback de segurança**: se a triagem retornar algo inesperado, o sistema direciona para um especialista padrão em vez de quebrar — importante para sistemas que dependem de resposta de IA para tomar decisões.
- **Agentes não inventam dados reais**: cada especialista foi instruído a admitir quando não tem acesso a informações do sistema real (como valores de fatura), orientando o usuário a buscar o canal correto em vez de inventar respostas.

## Sobre mim

Sou a Daiane, em transição de carreira para tecnologia e IA. Esse projeto foi minha forma de explorar sistemas multiagente — um padrão cada vez mais comum em produtos de atendimento automatizado, onde diferentes "especialistas" de IA trabalham juntos para resolver um problema.