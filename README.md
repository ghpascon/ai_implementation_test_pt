# 🤖 Agente de IA Simples

Um exemplo didático de como implementar um agente de IA pessoal usando Python e Poetry. Este projeto demonstra conceitos fundamentais de processamento de linguagem natural e arquitetura modular para agentes conversacionais.

## ✨ Funcionalidades

- **🧮 Calculadora Inteligente**: Realiza cálculos matemáticos básicos e avançados
- **📝 Gerenciador de Lembretes**: Adiciona, lista e remove lembretes com suporte a datas
- **🌤️ Consulta de Clima**: Informações meteorológicas (demonstração com dados mockados)
- **💬 Interface Conversacional**: Interação natural em português
- **🎨 Interface Rica**: Output colorido e formatado usando Rich

## 🏗️ Arquitetura

O projeto segue uma arquitetura modular e extensível:

```
src/ai_agent/
├── __init__.py          # Pacote principal
├── main.py              # Ponto de entrada
├── agent.py             # Lógica central do agente
├── tools.py             # Ferramentas especializadas
└── config.py            # Configurações
```

### Componentes Principais

- **AIAgent**: Classe principal que gerencia conversas e coordena ferramentas
- **BaseTool**: Classe abstrata para criar novas ferramentas
- **Tools**: Implementações específicas (Calculadora, Lembretes, Clima)
- **Config**: Gerenciamento centralizado de configurações

## 🚀 Instalação

### Pré-requisitos

- Python 3.9+
- Poetry (para gerenciamento de dependências)

### Passos de Instalação

1. **Clone ou baixe o projeto**
   ```bash
   cd test_ai
   ```

2. **Instale Poetry** (se não tiver instalado)
   ```bash
   # Windows (PowerShell)
   (Invoke-WebRequest -Uri https://install.python-poetry.org -UseBasicParsing).Content | python -
   
   # Linux/Mac
   curl -sSL https://install.python-poetry.org | python3 -
   ```

3. **Instale as dependências**
   ```bash
   poetry install
   ```

4. **Configure variáveis de ambiente** (opcional)
   ```bash
   cp .env.example .env
   # Edite o arquivo .env com suas chaves de API
   ```

## 🎯 Como Usar

### Modo Interativo (Recomendado)

```bash
# Ativa o ambiente virtual e executa o agente
poetry run ai-agent

# Ou usando Python diretamente
poetry run python -m ai_agent.main
```

### Modo de Mensagem Única

```bash
# Envia uma mensagem específica
poetry run ai-agent -m "Calcule 15 * 8 + 32"
poetry run ai-agent -m "Lembre-me de comprar leite"
```

## 💡 Exemplos de Uso

### Calculadora
```
Você: Calcule 25 * 4 + 10
Assistente: Resultado: 110

Você: Quanto é a raiz quadrada de 144?
Assistente: Resultado: 12.0
```

### Lembretes
```
Você: Lembre-me de ligar para o médico amanhã
Assistente: Lembrete adicionado: ligar para o médico

Você: Listar meus lembretes
Assistente: Seus lembretes:
1. ligar para o médico (Vencimento: 19/11/2025)
```

### Clima
```
Você: Como está o clima em Rio de Janeiro?
Assistente: Clima em Rio de Janeiro:
Temperatura: 28°C
Condição: Parcialmente nublado
(Esta é uma resposta de demonstração)
```

## 🔧 Desenvolvimento

### Executando Testes

```bash
poetry run pytest tests/ -v
```

### Formatação de Código

```bash
poetry run black src/ tests/
poetry run flake8 src/ tests/
```

### Verificação de Tipos

```bash
poetry run mypy src/
```

## 🛠️ Extensibilidade

### Criando uma Nova Ferramenta

1. **Herde da classe `BaseTool`**:

```python
from ai_agent.tools import BaseTool

class MinhaFerramenta(BaseTool):
    @property
    def name(self) -> str:
        return "minha_ferramenta"
    
    @property
    def description(self) -> str:
        return "Descrição da minha ferramenta"
    
    def execute(self, **kwargs) -> str:
        # Implementar lógica aqui
        return "Resultado da ferramenta"
```

2. **Registre a ferramenta no agente**:

```python
# Em agent.py, no __init__ do AIAgent
self.tools["minha_ferramenta"] = MinhaFerramenta()
```

3. **Adicione padrões de reconhecimento**:

```python
# Em agent.py, no intent_patterns
"minha_intencao": [
    r"padrão|regex|para|reconhecer",
    r"minha ferramenta"
]
```

### Integrando APIs Externas

Para usar APIs reais (OpenAI, OpenWeatherMap, etc.):

1. Adicione as chaves no arquivo `.env`
2. Implemente a integração na ferramenta correspondente
3. Trate erros de API adequadamente

## 📚 Conceitos Demonstrados

Este projeto ilustra:

- **Arquitetura Modular**: Separação clara de responsabilidades
- **Padrão Strategy**: Diferentes ferramentas implementando a mesma interface
- **Processamento de NLP**: Reconhecimento de intenções usando regex
- **Gerenciamento de Estado**: Persistência de dados (lembretes)
- **CLI Moderna**: Interface de linha de comando com Rich e Click
- **Boas Práticas Python**: Type hints, docstrings, testes

## 🔮 Próximos Passos

Para expandir este agente, considere:

1. **Integração com LLMs**: OpenAI GPT, Anthropic Claude, ou modelos locais
2. **Banco de Dados**: SQLite ou PostgreSQL para persistência robusta
3. **API REST**: Transformar em serviço web com FastAPI
4. **Interface Gráfica**: GUI com Tkinter, PyQt ou web interface
5. **Mais Ferramentas**: Email, agenda, controle de IoT, etc.
6. **Aprendizado**: Personalização baseada no histórico do usuário

## 🤝 Contribuição

Este é um projeto educacional. Sinta-se à vontade para:

- Adicionar novas ferramentas
- Melhorar o reconhecimento de intenções
- Implementar novos recursos
- Corrigir bugs ou melhorar a documentação

## 📄 Licença

Este projeto é de domínio público para fins educacionais.

## 👨‍💻 Autor

Criado como exemplo didático de implementação de agentes de IA em Python.

---

**💡 Dica**: Este projeto é um ponto de partida! Use-o como base para criar seu próprio agente de IA personalizado.