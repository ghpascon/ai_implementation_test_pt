"""
Agente de IA Principal
Implementa a lógica central do assistente pessoal.
"""

import re
from typing import Dict, List, Optional, Any
from rich.console import Console
from rich.panel import Panel
from rich.text import Text

from .tools import BaseTool, CalculatorTool, ReminderTool, WeatherTool
from .config import Config


class AIAgent:
    """Agente de IA conversacional com ferramentas integradas"""
    
    def __init__(self) -> None:
        self.console = Console()
        self.name = Config.AGENT_NAME
        self.version = Config.AGENT_VERSION
        
        # Inicializa as ferramentas disponíveis
        self.tools: Dict[str, BaseTool] = {
            "calculadora": CalculatorTool(),
            "lembretes": ReminderTool(),
            "clima": WeatherTool(),
        }
        
        # Padrões para reconhecimento de intenções
        self.intent_patterns = {
            "calculation": [
                r"calcul[ae]|matemática|soma|subtração|multiplicação|divisão",
                r"\d+\s*[\+\-\*/]\s*\d+",
                r"quanto é|resultado de"
            ],
            "reminder": [
                r"lembr[ae]|lembre-me|anotar|não esquecer",
                r"adicionar lembrete|novo lembrete",
                r"meus lembretes|listar lembretes"
            ],
            "weather": [
                r"clima|tempo|temperatura|previsão",
                r"como está o tempo|chovendo|sol"
            ],
            "greeting": [
                r"olá|oi|bom dia|boa tarde|boa noite|hey|hello",
                r"como vai|tudo bem|e aí"
            ],
            "help": [
                r"ajuda|help|o que você faz|comandos disponíveis",
                r"como usar|funcionalidades"
            ],
            "farewell": [
                r"tchau|até logo|adeus|bye|sair|exit|quit"
            ]
        }
    
    def _detect_intent(self, message: str) -> str:
        """
        Detecta a intenção do usuário baseado na mensagem
        
        Args:
            message: Mensagem do usuário
            
        Returns:
            Intenção detectada
        """
        message_lower = message.lower()
        
        for intent, patterns in self.intent_patterns.items():
            for pattern in patterns:
                if re.search(pattern, message_lower):
                    return intent
        
        return "general"
    
    def _extract_calculation(self, message: str) -> Optional[str]:
        """Extrai expressão matemática da mensagem"""
        # Procura por padrões matemáticos
        math_patterns = [
            r"(\d+(?:\.\d+)?\s*[\+\-\*/]\s*\d+(?:\.\d+)?(?:\s*[\+\-\*/]\s*\d+(?:\.\d+)?)*)",
            r"quanto é\s+(.+)",
            r"calcule\s+(.+)",
            r"resultado de\s+(.+)"
        ]
        
        for pattern in math_patterns:
            match = re.search(pattern, message, re.IGNORECASE)
            if match:
                return match.group(1).strip()
        
        return None
    
    def _extract_reminder_info(self, message: str) -> Dict[str, str]:
        """Extrai informações do lembrete da mensagem"""
        info = {"action": "add", "text": "", "date": ""}
        
        # Detecta ação
        if re.search(r"listar|mostrar|ver.*lembretes", message, re.IGNORECASE):
            info["action"] = "list"
            return info
        elif re.search(r"remover|deletar|excluir.*lembrete", message, re.IGNORECASE):
            info["action"] = "remove"
            # Tenta extrair índice
            index_match = re.search(r"(?:número|índice)?\s*(\d+)", message)
            if index_match:
                info["index"] = int(index_match.group(1))
            return info
        
        # Extrai texto do lembrete
        text_patterns = [
            r"lembr[ae](?:-me)?\s+(?:de\s+)?(.+?)(?:\s+para|$)",
            r"anotar\s+(.+?)(?:\s+para|$)",
            r"não esquecer\s+(?:de\s+)?(.+?)(?:\s+para|$)"
        ]
        
        for pattern in text_patterns:
            match = re.search(pattern, message, re.IGNORECASE)
            if match:
                info["text"] = match.group(1).strip()
                break
        
        # Extrai data se houver
        date_patterns = [
            r"para\s+(hoje|amanhã|\d{1,2}/\d{1,2}/\d{4})",
            r"em\s+(\d{1,2}/\d{1,2}/\d{4})",
            r"no dia\s+(\d{1,2}/\d{1,2}/\d{4})"
        ]
        
        for pattern in date_patterns:
            match = re.search(pattern, message, re.IGNORECASE)
            if match:
                info["date"] = match.group(1)
                break
        
        return info
    
    def _extract_city(self, message: str) -> str:
        """Extrai nome da cidade da mensagem"""
        # Padrões para extrair cidade
        city_patterns = [
            r"clima (?:em|de|da)\s+([^?!.]+)",
            r"tempo (?:em|de|da)\s+([^?!.]+)",
            r"temperatura (?:em|de|da)\s+([^?!.]+)",
        ]
        
        for pattern in city_patterns:
            match = re.search(pattern, message, re.IGNORECASE)
            if match:
                return match.group(1).strip()
        
        return "São Paulo"  # Cidade padrão
    
    def process_message(self, message: str) -> str:
        """
        Processa uma mensagem do usuário e retorna uma resposta
        
        Args:
            message: Mensagem do usuário
            
        Returns:
            Resposta do agente
        """
        if not message.strip():
            return "Por favor, digite uma mensagem válida."
        
        intent = self._detect_intent(message)
        
        try:
            if intent == "greeting":
                return self._handle_greeting()
            
            elif intent == "help":
                return self._handle_help()
            
            elif intent == "farewell":
                return self._handle_farewell()
            
            elif intent == "calculation":
                expression = self._extract_calculation(message)
                if expression:
                    return self.tools["calculadora"].execute(expression=expression)
                else:
                    return "Não consegui entender a expressão matemática. Pode reformular?"
            
            elif intent == "reminder":
                reminder_info = self._extract_reminder_info(message)
                return self.tools["lembretes"].execute(**reminder_info)
            
            elif intent == "weather":
                city = self._extract_city(message)
                return self.tools["clima"].execute(city=city)
            
            else:
                return self._handle_general(message)
                
        except Exception as e:
            return f"Desculpe, ocorreu um erro ao processar sua solicitação: {str(e)}"
    
    def _handle_greeting(self) -> str:
        """Trata saudações"""
        return (
            f"Olá! Eu sou o {self.name}, seu assistente pessoal. "
            "Como posso ajudá-lo hoje?\n\n"
            "Você pode me pedir para:\n"
            "• Fazer cálculos matemáticos\n"
            "• Gerenciar lembretes\n"
            "• Consultar o clima\n\n"
            "Digite 'ajuda' para ver mais opções!"
        )
    
    def _handle_help(self) -> str:
        """Fornece ajuda sobre as funcionalidades"""
        help_text = f"🤖 {self.name} v{self.version} - Funcionalidades:\n\n"
        
        for tool_name, tool in self.tools.items():
            help_text += f"📋 {tool.name.title()}: {tool.description}\n"
        
        help_text += (
            "\n💡 Exemplos de comandos:\n"
            "• 'Calcule 15 * 8 + 32'\n"
            "• 'Lembre-me de comprar leite'\n"
            "• 'Como está o clima em Rio de Janeiro?'\n"
            "• 'Listar meus lembretes'\n"
        )
        
        return help_text
    
    def _handle_farewell(self) -> str:
        """Trata despedidas"""
        return "Até logo! Foi um prazer ajudar você. 👋"
    
    def _handle_general(self, message: str) -> str:
        """Trata mensagens gerais não categorizadas"""
        return (
            "Desculpe, não entendi completamente sua solicitação. "
            "Posso ajudar com cálculos, lembretes e informações do clima. "
            "Digite 'ajuda' para ver exemplos de como me usar!"
        )
    
    def start_conversation(self) -> None:
        """Inicia uma conversa interativa com o usuário"""
        self.console.print(
            Panel(
                f"🤖 {self.name} v{self.version}\n"
                "Seu assistente pessoal inteligente",
                title="Bem-vindo!",
                title_align="center",
                style="blue"
            )
        )
        
        self.console.print("\n💡 Digite 'ajuda' para ver as funcionalidades ou 'sair' para encerrar.\n")
        
        while True:
            try:
                # Entrada do usuário
                user_input = self.console.input("[bold green]Você:[/bold green] ")
                
                # Verifica se o usuário quer sair
                if user_input.lower() in ['sair', 'exit', 'quit', 'tchau']:
                    response = self._handle_farewell()
                    self.console.print(f"[bold blue]Assistente:[/bold blue] {response}")
                    break
                
                # Processa a mensagem
                response = self.process_message(user_input)
                
                # Exibe a resposta
                self.console.print(f"[bold blue]Assistente:[/bold blue] {response}\n")
                
            except KeyboardInterrupt:
                self.console.print(f"\n[bold blue]Assistente:[/bold blue] {self._handle_farewell()}")
                break
            except EOFError:
                break