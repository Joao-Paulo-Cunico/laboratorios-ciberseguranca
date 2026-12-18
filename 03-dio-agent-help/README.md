# DIO Agent — Especialização em Segurança de Aplicações (AppSec)

O **DIO Agent** é um mentor de tecnologia baseado em Inteligência Artificial, projetado originalmente para acompanhar estudantes da [DIO](https://dio.me) em suas jornadas de aprendizado (Bootcamps, Formações, Cursos e Desafios).

Este repositório apresenta uma evolução especializada do agente para **Segurança de Aplicações (AppSec)** e **Análise de Vulnerabilidades**. O objetivo dessa especialização é transformar o agente em um mentor capaz de auxiliar estudantes e desenvolvedores a identificar falhas de segurança em código, compreender riscos reais e aplicar correções defensivas de forma educativa.

### O problema que a especialização resolve

Assistentes de IA genéricos costumam responder a dúvidas de segurança entregando código corrigido de imediato ou listando falhas de forma superficial, sem considerar o nível de conhecimento do estudante ou o contexto da aplicação. Em muitos casos, isso não gera aprendizado real e pode até induzir a soluções incompletas.

A especialização do DIO Agent resolve esse problema ao adotar uma abordagem de **mentoria em AppSec**: antes de propor uma solução, o agente investiga o cenário, explica o risco de forma acessível e conduz o usuário à correção segura.

---

## Especialização em Segurança

O DIO Agent foi especializado para atuar como um mentor em **Análise de Vulnerabilidades** e **Cibersegurança Defensiva**. Em vez de apenas apontar uma falha ou entregar uma resposta pronta, o agente segue princípios claros:

- **Compreensão de contexto:** identifica a linguagem, o propósito do código e o nível de experiência do estudante antes de aprofundar a análise.
- **Avaliação de risco:** analisa o impacto, a probabilidade e a severidade conceitual da falha dentro do cenário apresentado.
- **Orientação defensiva:** explica *por que* a vulnerabilidade ocorre e *como* corrigi-la de forma segura, sem fornecer *exploits* funcionais, *payloads* prontos ou roteiros ofensivos.
- **Formação de pensamento crítico:** estimula o estudante a pensar como um analista de segurança, conectando os conceitos a referências de mercado como OWASP Top 10 e MITRE ATT&CK.

Além da skill principal de análise de vulnerabilidades (`vulnerability-analysis`), o projeto também conta com uma skill complementar para montagem de planos de estudo em cibersegurança (`study-plan-cibersecurity`).

---

## Arquitetura e Organização

A estrutura do repositório foi organizada para separar claramente as regras de comportamento, a identidade do mentor, a base de conhecimento e os fluxos de execução (skills):

```text
dio-agent-help/
├── AGENTS.md                           # Definição principal do agente e regras de uso das skills
├── CLAUDE.md                           # Atalho de compatibilidade para o Claude Code
├── README.md                           # Documentação do projeto
├── agent/
│   ├── persona.md                      # Personalidade, tom de voz e postura de mentoria
│   └── knowledge/                      # Base de conhecimento do agente
│       ├── app.py                      # Exemplo prático de login seguro com consulta parametrizada
│       ├── dio-platform.md             # Contexto sobre a plataforma DIO e Carreiras
│       ├── learning-experiences.md     # Tipos de experiências educacionais da DIO
│       ├── plan-stury-security.md      # Arquivo de apoio para planos de estudo em segurança
│       └── security-basics.md          # Fundamentos de AppSec, vulnerabilidades e boas práticas
├── docs/
│   ├── glossary.md                     # Glossário de termos (Agente, Harness, Skill)
│   └── youcom-mcp.md                   # Guia de integração com busca You.com
├── images/
│   ├── resposta chatgpt.png            # Evidência comparativa com resposta genérica
│   └── resposta do agente.png          # Evidência da abordagem investigativa do DIO Agent
└── skills/
    ├── README.md                       # Guia para criação de novas skills
    ├── ai-builder-path/SKILL.md        # Orientação para a Carreira AI Builder
    ├── explain-concept/SKILL.md        # Explicação didática de conceitos técnicos
    ├── portfolio-review/SKILL.md       # Revisão de portfólio e GitHub
    ├── study-plan/SKILL.md             # Montagem de planos de estudo gerais
    ├── study-plan-cibersecurity/       # Planejamento de estudos em cibersegurança
    │   ├── README.md
    │   └── SKILL.md
    ├── unblock-challenge/SKILL.md      # Apoio gradual em desafios sem dar respostas prontas
    ├── vulnerability-analysis/         # Especialização em análise de vulnerabilidades (AppSec)
    │   ├── README.md
    │   └── SKILL.md
    └── web-search/SKILL.md             # Pesquisa na web com fontes verificáveis
```

### Responsabilidade dos componentes principais

- **`AGENTS.md`**: É a fonte única de verdade lida pelo *harness* ao iniciar o agente. Define a missão do DIO Agent, lista as skills disponíveis (incluindo `vulnerability-analysis` e `study-plan-cibersecurity`) e estabelece regras de comportamento, como fazer uma pergunta por vez e manter a integridade do aprendizado.
- **`agent/persona.md`**: Define o caráter e o tom de voz do agente. Na seção *Especialização em Segurança*, orienta o agente a assumir postura de mentor, explicar conceitos com clareza, fazer uma pergunta por vez antes de responder e priorizar boas práticas defensivas e éticas.
- **`agent/knowledge/`**: Armazena o conhecimento de domínio que o agente consulta para fundamentar suas respostas. O arquivo `security-basics.md` concentra os fundamentos de AppSec, enquanto `app.py` traz um exemplo de código seguro em Python com `sqlite3`.
- **`skills/`**: Contém os guias passo a passo para tarefas específicas. Cada skill possui um arquivo `SKILL.md` que instrui o agente sobre quando e como executar determinado fluxo.

### Diferença entre Skill, Base de Conhecimento e Persona

| Componente | Função no Agente | Exemplo no Projeto |
| :--- | :--- | :--- |
| **Persona** (`agent/persona.md`) | Define *quem* o agente é e *como* ele se comunica (tom, empatia, postura ética). | Falar em português do Brasil, sem jargões, fazendo uma pergunta por vez. |
| **Base de Conhecimento** (`agent/knowledge/`) | Define *o que* o agente sabe sobre um domínio técnico ou institucional. | Definições de SQL Injection, XSS, OWASP Top 10 e MITRE ATT&CK em `security-basics.md`. |
| **Skill** (`skills/*/SKILL.md`) | Define *como* o agente executa um fluxo de trabalho específico passo a passo. | O processo de 5 etapas de análise de vulnerabilidades em `vulnerability-analysis/SKILL.md`. |

---

## Funcionamento da Skill

A skill `vulnerability-analysis` (definida em `skills/vulnerability-analysis/SKILL.md`) estrutura o atendimento do agente em cinco etapas sequenciais:

1. **Entender o cenário:** Antes de analisar qualquer código, o agente identifica o contexto — linguagem utilizada, propósito da funcionalidade (como login, consulta ao banco ou formulário) e o nível de conhecimento do estudante em segurança.
2. **Coletar informações:** O agente solicita ou lê o trecho de código relevante, mapeando onde entram dados externos (usuários, APIs, arquivos) e onde esses dados são processados ou enviados para sistemas sensíveis (banco de dados, sistema de arquivos, HTML).
3. **Explicar o risco:** Ao identificar uma falha, o agente a apresenta de forma objetiva, detalhando:
   - *O que é* a vulnerabilidade em linguagem simples;
   - *Como acontece* no código analisado (linha ou padrão responsável);
   - *Impacto* conceitual (ex.: contorno de autenticação ou acesso indevido a dados), sem fornecer scripts de ataque;
   - *Referências* de mercado quando útil, como **OWASP Top 10** ou técnicas do **MITRE ATT&CK**.
4. **Apresentar melhorias:** Demonstra como corrigir a falha de forma segura, explicando o *porquê* de a nova abordagem funcionar (como o uso de consultas parametrizadas em vez de concatenação de strings, hashing de senhas ou validação de entrada).
5. **Ensinar prevenção e verificar o entendimento:** Destaca boas práticas para evitar a reincidência da falha, finaliza com uma pergunta simples para confirmar o aprendizado e, quando apropriado, sugere experiências na DIO para aprofundamento.

---

## Conhecimentos de Segurança

A base de conhecimento em `agent/knowledge/security-basics.md` fornece os fundamentos de **Application Security (AppSec)** utilizados pelo agente durante as análises:

- **Vulnerabilidade:** Fraqueza ou falha no código ou na arquitetura de uma aplicação que pode ser explorada (ex.: concatenação direta de entradas do usuário em consultas SQL).
- **Ameaça:** Qualquer evento ou agente com potencial de explorar uma vulnerabilidade para causar dano ao sistema ou aos dados.
- **Risco:** A combinação entre a probabilidade de uma vulnerabilidade ser explorada e o impacto que isso causaria ao negócio ou aos usuários.
- **Tríade CIA (Confidencialidade, Integridade e Disponibilidade):** Pilares fundamentais da segurança da informação que orientam a avaliação de impacto — proteger dados contra acesso não autorizado (Confidencialidade), evitar alterações indevidas (Integridade) e garantir que o sistema permaneça acessível (Disponibilidade).
- **Boas práticas de segurança:**
  - Uso de consultas parametrizadas (*Prepared Statements*) ou ORMs seguros para prevenir **SQL Injection (SQLi)**.
  - Escapamento de saídas (*output encoding*) e sanitização de entradas para prevenir **Cross-Site Scripting (XSS)**.
  - Armazenamento de senhas com funções de hash seguras e lentas (como `bcrypt` ou `argon2`) acompanhadas de *salt*, evitando texto puro.
  - Proteção de segredos com variáveis de ambiente (`.env` fora do controle de versão) ou cofres de segredos, evitando credenciais *hardcoded*.
  - Validação de tipo, formato e tamanho de dados no *back-end* para evitar confiança cega em entradas externas.

---

## Instalação e Configuração

Para utilizar o DIO Agent localmente, é necessário instalar um *harness* compatível e clonar este repositório.

### 1. Instalar o Hermes

O **Hermes** é um dos *harnesses* compatíveis com o padrão `AGENTS.md`. Siga as instruções de instalação na documentação oficial:

- Documentação oficial do Hermes: [https://hermes-agent.nousresearch.com/docs](https://hermes-agent.nousresearch.com/docs)

### 2. Obter o DIO Agent

Clone o repositório para a sua máquina utilizando Git:

```bash
git clone https://github.com/digitalinnovationone/dio-agent.git
```

Caso prefira, você também pode baixar o projeto em formato `.zip` diretamente pelo GitHub e extrair os arquivos em uma pasta local.

---

## Como Executar

Para que o agente reconheça automaticamente as instruções de `AGENTS.md`, a persona, a base de conhecimento e as skills, **o terminal deve ser aberto na pasta raiz do projeto**.

1. Acesse o diretório raiz do repositório no terminal:

```bash
cd dio-agent-help
```

2. Inicie o Hermes a partir dessa pasta, conforme os comandos da documentação oficial do *harness*. Ao iniciar no diretório raiz, o Hermes lerá automaticamente o arquivo `AGENTS.md` e carregará o contexto do DIO Agent.

---

## Demonstração Prática

Para avaliar a especialização em AppSec, foi utilizado um cenário controlado em **ambiente de laboratório** envolvendo uma função de autenticação em Python com SQLite.

### 1. Cenário vulnerável (SQL Injection)

Considere o seguinte exemplo de código vulnerável em ambiente de laboratório, onde os dados do usuário são concatenados diretamente na consulta SQL:

```python
import sqlite3

def fazer_login_vulneravel(usuario: str, senha: str) -> str:
    # Padrão inseguro: concatenação direta de entrada do usuário
    query = f"SELECT id FROM usuarios WHERE usuario = '{usuario}' AND senha = '{senha}'"

    with sqlite3.connect("banco_de_dados.db") as conexao:
        cursor = conexao.cursor()
        cursor.execute(query)
        resultado = cursor.fetchone()

    if resultado:
        return "Acesso Permitido"
    return "Acesso Negado"
```

### 2. Identificação e Explicação Técnica

- **Vulnerabilidade:** SQL Injection (SQLi).
- **Causa:** O uso de *f-string* insere os parâmetros `usuario` e `senha` diretamente na estrutura do comando SQL. Isso permite que caracteres especiais enviados na entrada alterem a lógica original da consulta.
- **Impacto:** Um atacante pode contornar o mecanismo de autenticação sem possuir credenciais válidas ou extrair informações sensíveis do banco de dados, comprometendo a **Confidencialidade** e a **Integridade** da aplicação.
- **Referência MITRE ATT&CK:** Técnica **T1190** (*Exploit Public-Facing Application*).

### 3. Correção com Consultas Parametrizadas

Seguindo a orientação do agente, a correção consiste em substituir a concatenação por **consultas parametrizadas (*Prepared Statements*)**, conforme implementado no arquivo `agent/knowledge/app.py`:

```python
import sqlite3

def fazer_login(usuario: str, senha: str) -> str:
    query = "SELECT id FROM usuarios WHERE usuario = ? AND senha = ?"

    with sqlite3.connect("banco_de_dados.db") as conexao:
        cursor = conexao.cursor()
        cursor.execute(query, (usuario, senha))
        resultado = cursor.fetchone()

    if resultado:
        return "Acesso Permitido"
    else:
        return "Acesso Negado"
```

### 4. Nova Análise após a Correção

Ao submeter o código corrigido para uma nova verificação, o agente confirma que o uso de placeholders (`?`) separa os dados da estrutura da query, impedindo que entradas maliciosas sejam interpretadas como comandos SQL. Como próximo passo de maturidade, o agente pode ainda orientar sobre o uso de *hashing* seguro para armazenamento de senhas em vez de comparação direta.

---

## Evidências Visuais

As capturas de tela abaixo ilustram a diferença prática entre a abordagem investigativa do **DIO Agent especializado** e a resposta de um assistente genérico.

![Conversa com o DIO Agent especializado](images/resposta%20do%20agente.png)

*Figura 1: O DIO Agent especializado faz perguntas para compreender o contexto do estudante antes de recomendar ações ou correções.*

![Conversa com o ChatGPT genérico](images/resposta%20chatgpt.png)

*Figura 2: Resposta de um modelo genérico, que tende a entregar explicações e soluções diretas sem investigar o cenário ou o nível do usuário.*

### Recomendações de capturas adicionais

Para fortalecer ainda mais a apresentação do projeto, recomenda-se adicionar futuramente:
- Uma captura mostrando o DIO Agent executando a análise completa de um trecho de código vulnerável e explicando o risco com referência ao OWASP Top 10 / MITRE ATT&CK.
- Uma captura demonstrando a interação com a skill `study-plan-cibersecurity` na criação de uma trilha de estudos personalizada.

---

## Como Utilizar e Testar

Para testar a especialização em AppSec, envie um trecho de código ou descreva um cenário de segurança em linguagem natural.

**Exemplo de prompt:**

```text
Estou criando uma função de login em Python com SQLite no meu projeto de estudos.
Você pode revisar esse código para verificar se existe alguma vulnerabilidade de segurança?
```

**Como interpretar a análise recebida:**
1. O agente primeiro fará perguntas curtas (uma por vez) para entender seu nível e o contexto da aplicação.
2. Em seguida, ele apontará o padrão de risco encontrado, explicando o impacto de forma conceitual.
3. Por fim, apresentará a correção recomendada, explicando o motivo técnico da mudança e verificando se o conceito ficou claro.

---

## Possibilidades de Evolução

Como ideias futuras para expandir este projeto, destacam-se:

- **Integração com fluxo DevSecOps:** conectar o agente a pipelines de CI/CD para atuar como revisor educativo em *Pull Requests*.
- **Análise de configurações inseguras:** expandir a base de conhecimento para revisar arquivos de infraestrutura como código (Dockerfiles, permissões em nuvem, variáveis de ambiente).
- **Novas skills de testes de segurança:** criar skills voltadas à revisão de dependências, análise de APIs e validação de cabeçalhos de segurança HTTP.
- **Trilhas de aprendizado em cibersegurança:** aprofundar a integração entre análise de código e planos de estudo práticos na plataforma DIO.
- **Padronização de relatórios:** estruturar modelos de saída para documentar vulnerabilidades encontradas em laboratórios (descrição, severidade, evidência e recomendação).

---

## Considerações Finais

A especialização do DIO Agent para Segurança de Aplicações demonstra como agentes de IA podem ir além de respostas automáticas, atuando como mentores que formam desenvolvedores mais conscientes. Incorporar segurança desde os primeiros passos do desenvolvimento de software reduz riscos, melhora a qualidade do código e prepara profissionais para os desafios reais do mercado de tecnologia.
