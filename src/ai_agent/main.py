"""
Ponto de entrada principal do Agente de IA
"""

import click
from rich.console import Console

from ai_agent import AIAgent
from ai_agent.config import Config


console = Console()


@click.command()
@click.option(
    "--interactive", "-i",
    is_flag=True,
    help="Inicia o modo interativo (padrão)"
)
@click.option(
    "--message", "-m",
    type=str,
    help="Envia uma mensagem única para o agente"
)
@click.version_option(version=Config.AGENT_VERSION)
def main(interactive: bool, message: str) -> None:
    """
    Agente de IA Simples - Seu assistente pessoal inteligente
    
    Este é um exemplo didático de como implementar um agente de IA
    simples usando Python. O agente pode:
    
    • Fazer cálculos matemáticos
    • Gerenciar lembretes
    • Consultar informações do clima
    • Manter conversas naturais
    """
    
    # Cria uma instância do agente
    agent = AIAgent()
    
    if message:
        # Modo de mensagem única
        response = agent.process_message(message)
        console.print(f"[bold blue]Resposta:[/bold blue] {response}")
    else:
        # Modo interativo (padrão)
        agent.start_conversation()


if __name__ == "__main__":
    main()