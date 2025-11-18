"""
Agente de IA Simples - Pacote Principal
Um assistente pessoal baseado em IA para tarefas cotidianas.
"""

__version__ = "0.1.0"
__author__ = "Seu Nome"

from .agent import AIAgent
from .tools import CalculatorTool, ReminderTool, WeatherTool

__all__ = ["AIAgent", "CalculatorTool", "ReminderTool", "WeatherTool"]