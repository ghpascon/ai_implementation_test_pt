"""
Testes para o Agente de IA
"""

import pytest
from ai_agent import AIAgent
from ai_agent.tools import CalculatorTool, ReminderTool


def test_agent_creation():
    """Testa a criação do agente"""
    agent = AIAgent()
    assert agent.name == "Assistente IA"
    assert len(agent.tools) == 3


def test_calculator_tool():
    """Testa a ferramenta de calculadora"""
    calc = CalculatorTool()
    
    # Teste básico
    result = calc.execute("2 + 2")
    assert "4" in result
    
    # Teste com multiplicação
    result = calc.execute("5 * 3")
    assert "15" in result
    
    # Teste com erro
    result = calc.execute("invalid")
    assert "Erro" in result


def test_reminder_tool():
    """Testa a ferramenta de lembretes"""
    reminder = ReminderTool()
    
    # Adicionar lembrete
    result = reminder.execute("add", text="Teste de lembrete")
    assert "adicionado" in result
    
    # Listar lembretes
    result = reminder.execute("list")
    assert "Teste de lembrete" in result


def test_intent_detection():
    """Testa a detecção de intenções"""
    agent = AIAgent()
    
    # Teste de saudação
    intent = agent._detect_intent("Olá, como vai?")
    assert intent == "greeting"
    
    # Teste de cálculo
    intent = agent._detect_intent("Quanto é 5 + 3?")
    assert intent == "calculation"
    
    # Teste de lembrete
    intent = agent._detect_intent("Lembre-me de comprar pão")
    assert intent == "reminder"


if __name__ == "__main__":
    pytest.main([__file__])