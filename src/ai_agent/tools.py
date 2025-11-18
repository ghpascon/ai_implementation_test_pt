"""
Ferramentas do Agente de IA
Implementa funcionalidades específicas que o agente pode usar.
"""

import json
import math
import operator
import re
from abc import ABC, abstractmethod
from datetime import datetime, timedelta
from pathlib import Path
from typing import Any, Dict, List, Optional

import requests
from .config import Config


class BaseTool(ABC):
    """Classe base para todas as ferramentas"""
    
    @property
    @abstractmethod
    def name(self) -> str:
        """Nome da ferramenta"""
        pass
    
    @property
    @abstractmethod
    def description(self) -> str:
        """Descrição da ferramenta"""
        pass
    
    @abstractmethod
    def execute(self, **kwargs: Any) -> str:
        """Executa a ferramenta"""
        pass


class CalculatorTool(BaseTool):
    """Ferramenta para cálculos matemáticos"""
    
    @property
    def name(self) -> str:
        return "calculadora"
    
    @property
    def description(self) -> str:
        return "Realiza cálculos matemáticos básicos e avançados"
    
    def execute(self, expression: str) -> str:
        """
        Executa uma expressão matemática
        
        Args:
            expression: Expressão matemática como string
            
        Returns:
            Resultado do cálculo
        """
        try:
            # Remove espaços e substitui alguns símbolos
            expression = expression.replace(" ", "")
            expression = expression.replace("x", "*")
            expression = expression.replace("÷", "/")
            
            # Lista de operadores e funções permitidos
            allowed_names = {
                k: v for k, v in math.__dict__.items()
                if not k.startswith("__")
            }
            
            # Adiciona funções built-in seguras
            safe_builtins = {
                "abs": abs,
                "round": round,
                "min": min,
                "max": max,
                "sum": sum,
                "len": len,
                "int": int,
                "float": float,
            }
            allowed_names.update(safe_builtins)
            
            # Avalia a expressão de forma segura
            result = eval(expression, {"__builtins__": {}}, allowed_names)
            
            return f"Resultado: {result}"
            
        except Exception as e:
            return f"Erro no cálculo: {str(e)}"


class ReminderTool(BaseTool):
    """Ferramenta para gerenciar lembretes"""
    
    @property
    def name(self) -> str:
        return "lembretes"
    
    @property
    def description(self) -> str:
        return "Adiciona, lista e remove lembretes"
    
    def __init__(self) -> None:
        Config.ensure_data_dir()
        self.reminders_file = Config.REMINDERS_FILE
        
    def _load_reminders(self) -> List[Dict[str, Any]]:
        """Carrega lembretes do arquivo"""
        if not self.reminders_file.exists():
            return []
        
        try:
            with open(self.reminders_file, 'r', encoding='utf-8') as f:
                return json.load(f)
        except Exception:
            return []
    
    def _save_reminders(self, reminders: List[Dict[str, Any]]) -> None:
        """Salva lembretes no arquivo"""
        with open(self.reminders_file, 'w', encoding='utf-8') as f:
            json.dump(reminders, f, ensure_ascii=False, indent=2)
    
    def execute(self, action: str, **kwargs: Any) -> str:
        """
        Gerencia lembretes
        
        Args:
            action: Ação a ser executada (add, list, remove)
            **kwargs: Argumentos adicionais
            
        Returns:
            Resultado da operação
        """
        if action == "add":
            return self._add_reminder(kwargs.get("text", ""), kwargs.get("date", ""))
        elif action == "list":
            return self._list_reminders()
        elif action == "remove":
            return self._remove_reminder(kwargs.get("index", 0))
        else:
            return "Ação não reconhecida. Use: add, list ou remove"
    
    def _add_reminder(self, text: str, date_str: str = "") -> str:
        """Adiciona um novo lembrete"""
        if not text:
            return "Erro: Texto do lembrete é obrigatório"
        
        reminders = self._load_reminders()
        
        reminder = {
            "id": len(reminders) + 1,
            "text": text,
            "created_at": datetime.now().isoformat(),
            "due_date": None
        }
        
        if date_str:
            try:
                # Tenta interpretar a data
                if "hoje" in date_str.lower():
                    reminder["due_date"] = datetime.now().isoformat()
                elif "amanhã" in date_str.lower():
                    reminder["due_date"] = (datetime.now() + timedelta(days=1)).isoformat()
                else:
                    # Formato básico: DD/MM/YYYY
                    date_match = re.search(r'(\d{1,2})/(\d{1,2})/(\d{4})', date_str)
                    if date_match:
                        day, month, year = map(int, date_match.groups())
                        reminder["due_date"] = datetime(year, month, day).isoformat()
            except ValueError:
                pass  # Ignora erros de data
        
        reminders.append(reminder)
        self._save_reminders(reminders)
        
        return f"Lembrete adicionado: {text}"
    
    def _list_reminders(self) -> str:
        """Lista todos os lembretes"""
        reminders = self._load_reminders()
        
        if not reminders:
            return "Nenhum lembrete encontrado."
        
        result = "Seus lembretes:\n"
        for i, reminder in enumerate(reminders, 1):
            due_info = ""
            if reminder.get("due_date"):
                due_date = datetime.fromisoformat(reminder["due_date"])
                due_info = f" (Vencimento: {due_date.strftime('%d/%m/%Y')})"
            
            result += f"{i}. {reminder['text']}{due_info}\n"
        
        return result.strip()
    
    def _remove_reminder(self, index: int) -> str:
        """Remove um lembrete pelo índice"""
        reminders = self._load_reminders()
        
        if not reminders or index < 1 or index > len(reminders):
            return "Erro: Lembrete não encontrado"
        
        removed = reminders.pop(index - 1)
        self._save_reminders(reminders)
        
        return f"Lembrete removido: {removed['text']}"


class WeatherTool(BaseTool):
    """Ferramenta para consultar informações do clima"""
    
    @property
    def name(self) -> str:
        return "clima"
    
    @property
    def description(self) -> str:
        return "Consulta informações do clima de uma cidade"
    
    def execute(self, city: str = "São Paulo") -> str:
        """
        Consulta o clima de uma cidade
        
        Args:
            city: Nome da cidade
            
        Returns:
            Informações do clima
        """
        # Implementação simplificada - na prática, use uma API real
        if not Config.WEATHER_API_KEY:
            # Resposta mockada para demonstração
            temperatures = {"São Paulo": 23, "Rio de Janeiro": 28, "Brasília": 25}
            temp = temperatures.get(city, 22)
            
            return (
                f"Clima em {city}:\n"
                f"Temperatura: {temp}°C\n"
                f"Condição: Parcialmente nublado\n"
                f"(Esta é uma resposta de demonstração)"
            )
        
        try:
            # Aqui você implementaria a integração com uma API real de clima
            # Exemplo: OpenWeatherMap API
            return f"Informações do clima para {city} não disponíveis no momento."
        except Exception as e:
            return f"Erro ao consultar clima: {str(e)}"