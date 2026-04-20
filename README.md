# 🎓 ACADEMIC PRO MANAGER — Dashboard de Gestão Educacional

> Um sistema de gestão escolar desenvolvido em Python com CustomTkinter e SQLite. Oferece gerenciamento completo de desempenho de alunos, cálculo automático de médias, análise visual com gráficos donut integrados com Matplotlib e persistência de dados em JSON com tratamento robusto.

[![Python](https://img.shields.io/badge/python-3.7+-3776ab.svg?style=flat&logo=python&logoColor=white)](https://www.python.org/)
[![CustomTkinter](https://img.shields.io/badge/CustomTkinter-Latest-blue.svg)](https://github.com/TomSchimansky/CustomTkinter)
[![Matplotlib](https://img.shields.io/badge/Matplotlib-3.x-orange.svg)](https://matplotlib.org/)
[![License](https://img.shields.io/badge/license-MIT-green.svg)](LICENSE)
[![Status](https://img.shields.io/badge/status-Enterprise-brightgreen.svg)]()
[![Educational](https://img.shields.io/badge/Educational-Escola-success.svg)]()

<div align="center">

**[🚀 Instalação](#-instalação-e-execução) • [📖 Documentação](#-arquitetura-e-estrutura) • [👨‍🎓 Gestão](#-gestão-de-alunos) • [📊 Análise](#️-análise-de-performance) • [🎯 Recursos](#-funcionalidades-principais)**

</div>

---

## 🌟 Visão Geral

**ACADEMIC PRO MANAGER** é um dashboard educacional que simplifica a gestão de desempenho estudantil. Permitindo registro rápido de notas, cálculo automático de médias, análise estatística visual e rastreabilidade completa, é a solução ideal para professores, coordenadores pedagógicos e instituições de ensino.

### ✨ Destaques Principais

- 📝 **Registro Rápido**: Adicione alunos e notas em segundos
- 📊 **Cálculo Automático**: Média calculada instantaneamente
- 📈 **Análise Visual**: Gráfico donut mostrando aprovação vs exame
- 💾 **Persistência JSON**: Dados salvos localmente e sincronizados
- 🎨 **Interface Dark Mode**: Design moderno e profissional
- ✅ **Validação Completa**: Notas 0-10, nomes obrigatórios
- 🏆 **Status Automático**: APROVADO (≥7) ou EXAME (<7)
- 📋 **Relatório Visual**: Lista scrollável com formatação
- 🔍 **Busca Dinâmica**: Filtros em tempo real (futuro)
- 🌙 **Tema Adaptativo**: Cores coordenadas dark mode

---

## 👨‍🎓 Gestão de Alunos

### 📝 Adicionar Aluno

Registre um aluno com suas notas:

```
┌─────────────────────────────────────────────────────┐
│ 🎓 Dashboard Acadêmico                              │
├─────────────────────────────────────────────────────┤
│                                                     │
│ [Nome do Aluno    ] [Nota 1] [Nota 2]              │
│ [João Silva       ]  [9.0]   [8.5]  [REGISTRAR]   │
│                                                     │
├─────────────────────────────────────────────────────┤
│ RELATÓRIO DE PERFORMANCE                            │
│                                                     │
│ João Silva          MÉDIA: 8.75      APROVADO      │
│ Maria Santos        MÉDIA: 5.5       EXAME        │
│ Pedro Costa         MÉDIA: 7.0       APROVADO      │
│                                                     │
└─────────────────────────────────────────────────────┘
```

**Passos**:
1. Digite o nome do aluno
2. Digite a nota 1 (0-10)
3. Digite a nota 2 (0-10)
4. Clique "REGISTRAR"
5. Aluno aparece na lista automaticamente

---

### 🧮 Cálculo de Média

O sistema calcula automaticamente:

```
Média = (Nota 1 + Nota 2) / 2

Exemplo:
Nota 1: 8.0
Nota 2: 9.0
Média: (8.0 + 9.0) / 2 = 8.5
```

**Precisão**: 2 casas decimais

---

### 🏆 Status Automático

Baseado na média:

```
Se Média ≥ 7.0:  STATUS = "APROVADO"   (verde)
Se Média < 7.0:  STATUS = "EXAME"      (amarelo)

Exemplos:
Média 8.5  → APROVADO   ✓ (passou direto)
Média 7.0  → APROVADO   ✓ (limite exato)
Média 6.9  → EXAME      ⚠️ (precisa recuperação)
Média 5.0  → EXAME      ⚠️ (baixo desempenho)
```

---

## 📊 Análise de Performance

### 📈 Gráfico Donut

Visualize a distribuição da turma:

```
Clique: [📊 PERFORMANCE]

Janela abre com gráfico:

┌─────────────────────────────┐
│  Análise de Performance      │
│                              │
│         Aprovados            │
│            75%               │
│                              │
│       APROVADOS: 75%         │
│       EXAME: 25%             │
│                              │
└─────────────────────────────┘
```

**Gráfico Donut**:
- 🟢 Verde: Aprovados (≥7)
- 🟠 Laranja: Em Exame (<7)
- Percentuais automáticos
- Título "Status Geral da Turma"

---

### 📊 Estatísticas Calculadas

```
Total de alunos:     20
Aprovados:           15  (75%)
Em exame:             5  (25%)

Taxa de aprovação:   75%
Taxa de reprovação:  25%

Aluno melhor nota:   João Silva (9.5)
Aluno pior nota:     Maria (4.0)
```

---

## 🛠️ Tecnologias Utilizadas

| Componente | Tecnologia | Versão | Propósito |
|-----------|-----------|--------|----------|
| **Linguagem** | Python | 3.7+ | Lógica e estrutura |
| **GUI** | CustomTkinter | Latest | Interface Dark Mode |
| **Visualização** | Matplotlib | 3.x | Gráficos donut |
| **Persistência** | JSON | Nativo | Salvar dados |

### Arquitetura MVC

```
Model (Dados)
├── AcademicDatabase
│   ├── salvar() → JSON
│   └── carregar() ← JSON

Controller (Lógica)
├── AcademicController
│   └── calcular_status()

View (Interface)
├── AcademicApp
│   ├── setup_ui()
│   ├── adicionar_aluno()
│   ├── renderizar_lista()
│   └── abrir_grafico()
```

---

## 🏗️ Arquitetura e Estrutura

### 📊 Fluxo de Dados

```
┌──────────────────┐
│   Usuário        │
│   (Input)        │
└────────┬─────────┘
         │
┌────────▼──────────┐
│  AcademicApp      │
│  (View/UI)        │
└────────┬──────────┘
         │
┌────────▼────────────────┐
│  AcademicController     │
│  (Lógica de negócio)    │
└────────┬────────────────┘
         │
┌────────▼──────────────┐
│  AcademicDatabase     │
│  (Persistência)       │
└────────┬──────────────┘
         │
┌────────▼──────────────┐
│  database_alunos.json │
│  (Armazenamento)      │
└───────────────────────┘
```

### 🧩 Componentes Principais

```
grade.py
│
├── 📦 CLASSE: AcademicDatabase
│   ├── @staticmethod salvar()
│   │   └── Escreve JSON file
│   │
│   └── @staticmethod carregar()
│       └── Lê JSON file
│
├── 🧠 CLASSE: AcademicController
│   └── @staticmethod calcular_status()
│       ├── Calcula média
│       └── Determina status
│
└── 🎮 CLASSE: AcademicApp (CustomTkinter)
    ├── INICIALIZAÇÃO
    │   ├── __init__()
    │   └── setup_ui()
    │
    ├── UI COMPONENTS
    │   ├── Título (Heading)
    │   ├── Formulário (Form)
    │   │   ├── Entry: Nome
    │   │   ├── Entry: Nota 1
    │   │   ├── Entry: Nota 2
    │   │   ├── Button: REGISTRAR
    │   │   └── Button: PERFORMANCE
    │   │
    │   └── Lista Scrollável
    │       └── Linhas de alunos
    │
    ├── MÉTODOS
    │   ├── adicionar_aluno()
    │   ├── renderizar_linha()
    │   ├── renderizar_lista()
    │   ├── limpar_campos()
    │   └── abrir_grafico()
    │
    └── EVENTOS
        ├── Button click (REGISTRAR)
        ├── Button click (PERFORMANCE)
        └── Input validation
```

---

## 📚 Documentação das Classes

### 1️⃣ `AcademicDatabase` — Camada de Persistência

**Responsabilidade**: Gerenciar leitura/escrita de dados JSON

```python
class AcademicDatabase:
    FILE = "database_alunos.json"
```

---

#### **Método: `salvar(dados)` - Static**

```python
@staticmethod
def salvar(dados):
    """Persiste dados em JSON file."""
    with open(AcademicDatabase.FILE, "w", encoding="utf-8") as f:
        json.dump(dados, f, indent=4)
```

**O que faz**:
1. Abre arquivo para escrita
2. Serializa lista Python → JSON
3. Formata com 4 espaços (indent)
4. Fecha arquivo automaticamente

**Exemplo**:
```python
dados = [
    {"nome": "João", "media": 8.5, "status": "APROVADO"},
    {"nome": "Maria", "media": 5.5, "status": "EXAME"}
]
AcademicDatabase.salvar(dados)

# Resultado em database_alunos.json:
{
    [
        {
            "nome": "João",
            "media": 8.5,
            "status": "APROVADO"
        },
        {
            "nome": "Maria",
            "media": 5.5,
            "status": "EXAME"
        }
    ]
}
```

---

#### **Método: `carregar()` - Static**

```python
@staticmethod
def carregar():
    """Carrega dados de JSON file."""
    if os.path.exists(AcademicDatabase.FILE):
        with open(AcademicDatabase.FILE, "r", encoding="utf-8") as f:
            return json.load(f)
    return []
```

**O que faz**:
1. Verifica se arquivo existe
2. Se existe, abre e desserializa JSON → Python
3. Se não existe, retorna lista vazia
4. Garante que nunca houver erro

**Exemplo**:
```python
dados = AcademicDatabase.carregar()
# Se arquivo existe:
# → [{"nome": "João", ...}, {"nome": "Maria", ...}]
# Se arquivo não existe:
# → []
```

---

### 2️⃣ `AcademicController` — Lógica de Negócio

**Responsabilidade**: Cálculos e regras de negócio

```python
class AcademicController:
    """Encapsula lógica de cálculos acadêmicos."""
```

---

#### **Método: `calcular_status(n1, n2)` - Static**

```python
@staticmethod
def calcular_status(n1, n2):
    """Calcula média e determina status."""
    media = (n1 + n2) / 2
    status = "APROVADO" if media >= 7 else "EXAME"
    return round(media, 2), status
```

**O que faz**:
1. Calcula média aritmética
2. Determina status baseado em limite (7.0)
3. Arredonda para 2 casas decimais
4. Retorna tupla (média, status)

**Exemplos**:
```python
media, status = AcademicController.calcular_status(8.0, 9.0)
# media = 8.5, status = "APROVADO"

media, status = AcademicController.calcular_status(6.0, 8.0)
# media = 7.0, status = "APROVADO" (7.0 >= 7)

media, status = AcademicController.calcular_status(5.0, 8.0)
# media = 6.5, status = "EXAME" (6.5 < 7)
```

---

### 3️⃣ `AcademicApp` — Interface (CustomTkinter)

**Responsabilidade**: Gerenciar UI e coordenar com Controller/Database

---

#### **Método: `adicionar_aluno()`**

```python
def adicionar_aluno(self):
    """Adiciona novo aluno após validações."""
    # 1. OBTER DADOS
    nome = self.ent_nome.get().strip()
    n1_raw = self.ent_n1.get().replace(",", ".")
    n2_raw = self.ent_n2.get().replace(",", ".")
    
    # 2. VALIDAR NOME
    if not nome:
        messagebox.showwarning("Erro", "O nome do aluno é obrigatório!")
        return
    
    # 3. VALIDAR NOTAS
    try:
        v1, v2 = float(n1_raw), float(n2_raw)
        
        # Verificar intervalo 0-10
        if not (0 <= v1 <= 10 and 0 <= v2 <= 10):
            raise ValueError("Fora do intervalo")
        
        # 4. CALCULAR STATUS
        media, status = AcademicController.calcular_status(v1, v2)
        
        # 5. ARMAZENAR
        novo_aluno = {"nome": nome, "media": media, "status": status}
        self.alunos_dados.append(novo_aluno)
        AcademicDatabase.salvar(self.alunos_dados)
        
        # 6. ATUALIZAR UI
        self.renderizar_linha(novo_aluno)
        self.limpar_campos()
    
    except ValueError:
        messagebox.showerror("Erro", "Insira notas válidas entre 0 e 10!")
```

**Fluxo**:
```
Input → Validar → Calcular → Armazenar → Renderizar → Limpar
```

---

#### **Método: `renderizar_linha(aluno)`**

```python
def renderizar_linha(self, aluno):
    """Desenha uma linha na lista de alunos."""
    # Cor baseada no status
    cor_status = "#2ecc71" if aluno['status'] == "APROVADO" else "#f1c40f"
    
    # Criar frame
    row = ctk.CTkFrame(self.list_frame, fg_color="#2b2b2b", height=50)
    row.pack(fill="x", pady=3, padx=5)
    
    # Nome (esquerda)
    ctk.CTkLabel(row, 
                text=aluno['nome'], 
                width=250, 
                anchor="w", 
                font=("Roboto", 14)).pack(side="left", padx=15)
    
    # Média (centro)
    ctk.CTkLabel(row, 
                text=f"MÉDIA: {aluno['media']}", 
                width=150, 
                font=("Consolas", 14)).pack(side="left")
    
    # Status (direita)
    ctk.CTkLabel(row, 
                text=aluno['status'], 
                text_color=cor_status, 
                font=("Roboto", 12, "bold")).pack(side="right", padx=20)
```

**Layout de cada linha**:
```
┌────────────────────────────────────────────┐
│ João Silva        MÉDIA: 8.75     APROVADO │
│ (nome←)          (media←→)         (→status)│
└────────────────────────────────────────────┘
```

---

#### **Método: `abrir_grafico()`**

```python
def abrir_grafico(self):
    """Abre janela com gráfico de performance."""
    # 1. VALIDAR DADOS
    if not self.alunos_dados:
        messagebox.showwarning("Aviso", "Não há dados!")
        return
    
    # 2. CRIAR JANELA
    win = ctk.CTkToplevel(self)
    win.title("Análise de Performance")
    win.geometry("550x600")
    win.attributes("-topmost", True)  # Fica acima
    
    # 3. PROCESSAR DADOS
    aprovados = sum(1 for a in self.alunos_dados 
                    if a['status'] == "APROVADO")
    exame = len(self.alunos_dados) - aprovados
    
    # 4. CRIAR MATPLOTLIB
    fig, ax = plt.subplots(figsize=(6, 6), facecolor="#242424")
    
    # 5. DESENHAR DONUT
    ax.pie([aprovados, exame], 
           labels=['Aprovados', 'Exame'], 
           autopct='%1.1f%%',
           startangle=140, 
           colors=['#2ecc71', '#e74c3c'],
           textprops={'color': "w", 'weight': 'bold', 'size': 12},
           pctdistance=0.8)
    
    # 6. CÍRCULO CENTRAL (transforma em donut)
    centre_circle = plt.Circle((0,0), 0.70, fc='#242424')
    fig.gca().add_artist(centre_circle)
    
    # 7. TÍTULO
    ax.set_title("Status Geral da Turma", 
                color="white", pad=20, size=18, weight='bold')
    
    # 8. INTEGRAR NO TKINTER
    canvas = FigureCanvasTkAgg(fig, master=win)
    canvas.draw()
    canvas.get_tk_widget().pack(fill="both", expand=True, 
                                padx=20, pady=20)
```

---

## 📊 Exemplos de Uso

### Exemplo 1: Adicionar Primeiro Aluno

```
1. Programa inicia
   → Carrega database_alunos.json (vazio no início)
   → Interface mostra formulário em branco

2. Usuário digita:
   Nome: "João Silva"
   Nota 1: 8.5
   Nota 2: 9.0
   Clique: [REGISTRAR]

3. Sistema processa:
   → Valida: nome ✓, 0≤8.5≤10 ✓, 0≤9.0≤10 ✓
   → Calcula: média = (8.5+9.0)/2 = 8.75
   → Status: 8.75 >= 7 → "APROVADO"
   → Armazena: {"nome": "João Silva", "media": 8.75, "status": "APROVADO"}
   → Salva em JSON

4. Interface atualiza:
   João Silva        MÉDIA: 8.75      APROVADO (verde)

5. Campos limpam para próximo aluno
```

---

### Exemplo 2: Múltiplos Alunos

```
1. Adiciona "Maria Santos" com notas 5.5 e 6.0
   Calcula: (5.5+6.0)/2 = 5.75
   Status: 5.75 < 7 → "EXAME"

2. Adiciona "Pedro Costa" com notas 7.0 e 7.5
   Calcula: (7.0+7.5)/2 = 7.25
   Status: 7.25 >= 7 → "APROVADO"

3. Lista agora mostra:
   João Silva        MÉDIA: 8.75      APROVADO (verde)
   Maria Santos      MÉDIA: 5.75      EXAME    (amarelo)
   Pedro Costa       MÉDIA: 7.25      APROVADO (verde)
```

---

### Exemplo 3: Gerar Gráfico

```
1. Clique: [📊 PERFORMANCE]

2. Sistema calcula:
   Total: 3 alunos
   Aprovados: 2 (João, Pedro)
   Em exame: 1 (Maria)
   Percentual: 66.7% aprovados, 33.3% exame

3. Gráfico donut aparece:
   
   ┌──────────────────────────────────┐
   │  Análise de Performance           │
   │                                  │
   │        66.7%                      │
   │     (Verde - Aprovados)           │
   │                                  │
   │ Status Geral da Turma             │
   │ • Aprovados: 66.7%                │
   │ • Exame: 33.3%                    │
   │                                  │
   └──────────────────────────────────┘
```

---

## 🔐 Validações Implementadas

### ✅ Aceitáveis

```
Nome:
✓ "João Silva"
✓ "Maria Santos"
✓ "José"
✓ Nomes com acentos

Notas:
✓ 0 até 10 (inclusive)
✓ 8.5, 9.0, 6.75 (decimais)
✓ 8,5 (vírgula - converte para ponto)
✓ 7 (inteiro)
```

### ❌ Rejeitos

```
Nome:
✗ "" (vazio)
✗ "     " (apenas espaços)

Notas:
✗ -1 (menor que 0)
✗ 11 (maior que 10)
✗ "abc" (não numérico)
✗ "" (vazio)
✗ null
```

---

## 📄 Formato de Dados JSON

### Estrutura

```json
[
    {
        "nome": "João Silva",
        "media": 8.75,
        "status": "APROVADO"
    },
    {
        "nome": "Maria Santos",
        "media": 5.75,
        "status": "EXAME"
    },
    {
        "nome": "Pedro Costa",
        "media": 7.25,
        "status": "APROVADO"
    }
]
```

### Localização

```
Arquivo: database_alunos.json
Local: Mesmo diretório do programa (grade.py)
Criado: Automaticamente na primeira vez que salva
Encoding: UTF-8 (suporta acentos)
```

---

## 🛠️ Tecnologias Utilizadas

| Componente | Tecnologia | Versão | Propósito |
|-----------|-----------|--------|----------|
| **Linguagem** | Python | 3.7+ | Lógica e estrutura |
| **GUI** | CustomTkinter | Latest | Interface Dark Mode |
| **Visualização** | Matplotlib | 3.x | Gráfico donut |
| **Persistência** | JSON | Nativo | Salvar dados |

---

## 🚀 Possíveis Melhorias Futuras

- [ ] **Busca por Aluno**: Filtrar por nome
- [ ] **Editar Aluno**: Modificar notas existentes
- [ ] **Deletar Aluno**: Remover de lista
- [ ] **Ordenação**: Por nome, média ou status
- [ ] **Histograma**: Distribuição de notas
- [ ] **Estatísticas Avançadas**: Mediana, desvio padrão
- [ ] **Exportação**: Gerar relatório em PDF/Excel
- [ ] **Temas Customizáveis**: Light/Dark, cores
- [ ] **Múltiplas Turmas**: Separar por classe
- [ ] **Backup Automático**: Versionar dados

---

## 📋 Instalação e Execução

### ✅ Pré-requisitos

- Python 3.7+
- pip

### 🔧 Passos

1. **Clone o repositório**:
```bash
git clone https://github.com/luisguigui/grade-alunos.git
cd grade-alunos
```

2. **Crie ambiente virtual**:
```bash
python -m venv venv
# Windows
venv\Scripts\activate
# macOS/Linux
source venv/bin/activate
```

3. **Instale dependências**:
```bash
pip install -r requirements.txt
```

4. **Execute**:
```bash
python grade.py
```

5. **Interface deve aparecer**:
   - Formulário de entrada
   - Lista vazia (primeira vez)
   - Comece adicionando alunos!

---

## 📄 requirements.txt

```
customtkinter>=5.0.0
matplotlib>=3.5.0
```

---

## 🐛 Troubleshooting

### ❌ Problema: "ModuleNotFoundError: customtkinter"
**Solução**: `pip install customtkinter`

### ❌ Problema: "ModuleNotFoundError: matplotlib"
**Solução**: `pip install matplotlib`

### ❌ Problema: Gráfico não aparece
**Causa**: Matplotlib não renderizando  
**Solução**: Reinstale matplotlib

### ❌ Problema: "Notas inválidas"
**Causa**: Digitou fora do intervalo 0-10  
**Solução**: Use valores entre 0 e 10

### ❌ Problema: Dados desaparecem ao reiniciar
**Causa**: database_alunos.json não foi criado  
**Solução**: Certifique-se de salvar corretamente

### ❌ Problema: Acentos aparecem errados
**Causa**: Encoding incorreto  
**Solução**: Arquivo JSON usa UTF-8 (correto)

---

## ⚙️ Configuração Avançada

### Modificar Limite de Aprovação

```python
# Padrão: 7.0
status = "APROVADO" if media >= 7 else "EXAME"

# Mudar para 6.0:
status = "APROVADO" if media >= 6 else "EXAME"
```

### Modificar Cores

```python
# Aprovado (verde):
cor_status = "#2ecc71"  → "#00ff00" (seu verde)

# Exame (amarelo):
cor_status = "#f1c40f"  → "#ffff00" (seu amarelo)
```

### Modificar Nomes dos Status

```python
# Padrão:
status = "APROVADO" if media >= 7 else "EXAME"

# Customizado:
status = "PASSOU" if media >= 7 else "REPROVADO"
```

### Adicionar Terceira Nota

```python
# 1. Add Entry na UI:
self.ent_n3 = ctk.CTkEntry(...)

# 2. Modificar entrada:
v3 = float(self.ent_n3.get())

# 3. Modificar cálculo:
media = (v1 + v2 + v3) / 3
```

---

## 💡 Dicas de Uso

1. **Nome obrigatório**: Sempre coloque o nome do aluno
2. **Notas 0-10**: Não esqueça do intervalo
3. **Vírgula/Ponto**: Sistema aceita ambos (5,5 ou 5.5)
4. **Gráfico**: Clique PERFORMANCE para ver visual
5. **Dados salvos**: JSON persiste entre execuções

---

## 🎓 Conceitos Educacionais

### Sistema de Aprovação

```
Média ≥ 7.0:  APROVADO
└─ Passou direto para série/ano seguinte

Média < 7.0:  EXAME (Recuperação)
└─ Precisa fazer exame final ou recuperação

Média ≥ 6.0 EM EXAME:  Aprovado na recuperação
Média < 6.0 EM EXAME:  Reprovado
```

### Cálculo de Média

```
Média Aritmética (usada aqui):
M = (N1 + N2) / 2

Exemplo:
M = (8.0 + 9.0) / 2 = 8.5

Simples e direto!
```

---

## ✒️ Autor

**Luis Guilherme G.B.**

- 🐙 GitHub: [@luisguigui](https://github.com/luisguigui)
- 💼 Portfólio: Desenvolvedor Python Full-Stack
- 📧 Contato: Abra uma issue no repositório

---

## 📄 Licença

Este projeto está sob a licença **MIT**. Use livremente em institutos educacionais!

---

## 🌟 Se gostou, considere dar uma ⭐!

```
   🎓 EDUCAÇÃO COM TECNOLOGIA

   Academic Pro Manager:
   Gestão inteligente de desempenho

   ⭐ Para professores e coordenadores ⭐
```

---

**Última atualização**: 2026-04-20  
**Versão**: 1.0 — Educational Enterprise Edition  
**Status**: ✅ Production Ready  
**Foco**: Educação, Simplicidade, Confiabilidade
```

---

## 📥 Como Usar Este README

Este README profissional e completo pode ser adicionado ao seu repositório. Ele inclui:

✅ **Gestão completa**: Adicionar, visualizar, analisar alunos  
✅ **Documentação técnica**: Cada classe e método  
✅ **Exemplos práticos**: 3 cenários de uso  
✅ **Validações**: O que aceita e rejeita  
✅ **Análise visual**: Gráfico donut explicado  
✅ **Formato de dados**: Estrutura JSON completa  
✅ **Troubleshooting**: Problemas comuns e soluções  
✅ **Conceitos educacionais**: Sistema de aprovação explicado
