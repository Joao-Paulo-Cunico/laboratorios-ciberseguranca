# Experimento de Keylogger Simulado (Python)

> **Aviso de uso educacional:** Este projeto foi desenvolvido exclusivamente para fins educacionais durante estudos de cibersegurança. Todos os testes foram realizados em ambiente controlado e com autorização. Não utilize este código para monitorar ou capturar dados de terceiros sem consentimento explícito.

---

## 1. Sobre o projeto

Este experimento demonstra, em ambiente controlado, o funcionamento de um **keylogger** desenvolvido em Python.

Um keylogger é um programa capaz de registrar eventos de teclado (teclas pressionadas pelo usuário) e, dependendo de sua implementação, armazenar esses registros localmente ou enviá-los remotamente. O projeto reúne duas abordagens registradas no repositório: uma simulação local segura baseada em entrada explícita no console ([`keylogger.pyw`](keylogger.pyw)) e um experimento de captura de eventos de teclado com envio periódico por e-mail ([`keyloger_email.py`](keyloger_email.py)).

---

## 2. Objetivos de aprendizagem

- **Compreensão da captura de eventos de teclado:** entender como bibliotecas de monitoramento de entrada capturam teclas pressionadas e tratam teclas especiais.
- **Entendimento dos riscos relacionados à privacidade:** visualizar como informações digitadas (como textos, credenciais e mensagens) podem ser expostas caso um dispositivo seja comprometido.
- **Identificação de possíveis ameaças à segurança da informação:** reconhecer mecanismos de exfiltração de dados (como envio automatizado via SMTP) e a importância de controles preventivos.

---

## 3. Tecnologias utilizadas

- **Python 3**
- **`pynput` (`pynput.keyboard`):** utilizada em `keyloger_email.py` para escutar eventos de teclado em segundo plano (`keyboard.Listener`).
- **`smtplib` e `email.mime.text.MIMEText`:** módulos da biblioteca padrão do Python utilizados para autenticação SMTP com TLS (`smtp.gmail.com`, porta `587`) e envio dos registros por e-mail.
- **`threading.Timer`:** módulo da biblioteca padrão utilizado para agendar o envio periódico dos dados capturados a cada 60 segundos.
- **`pathlib` (`Path`):** módulo da biblioteca padrão utilizado em `keylogger.pyw` para manipulação do caminho do arquivo de log local (`log.txt`).

---

## 4. Estrutura do projeto

```text
Keylogger/
├── images/
│   ├── imagem1.png
│   ├── imagem2.png
│   ├── imagem3.png
│   └── imagem4.png
├── keyloger_email.py
├── keylogger.pyw
├── log.txt
└── README.md
```

- [`keylogger.pyw`](keylogger.pyw): simulação local segura que solicita entradas via `input("> ")` e grava cada linha digitada no arquivo `log.txt` até que o usuário digite `sair`.
- [`keyloger_email.py`](keyloger_email.py): script que utiliza `pynput.keyboard.Listener` para capturar teclas pressionadas e `smtplib` + `threading.Timer` para enviar o conteúdo acumulado por e-mail a cada 60 segundos.
- [`log.txt`](log.txt): arquivo de texto contendo registros de testes realizados durante os experimentos de captura.
- `images/`: diretório com as capturas de tela (`imagem1.png` a `imagem4.png`) que ilustram cada etapa do experimento.

---

## 5. Funcionamento do experimento

### 5.1. Simulação local em arquivo ([`keylogger.pyw`](keylogger.pyw))
O arquivo `keylogger.pyw` implementa uma simulação controlada sem captura global de sistema:
- Exibe a mensagem `"Simulação segura. Digite texto; 'sair' encerra."`.
- Lê entradas diretamente pelo terminal (`input("> ")`).
- Chama `registrar_evento(texto)` para gravar cada entrada em `log.txt` no modo append (`"a"`), com codificação UTF-8, até que `sair` seja digitado.

Durante os testes, o arquivo [`log.txt`](log.txt) registrou entradas de texto digitadas no ambiente controlado, incluindo marcações de teclas especiais observadas nos experimentos (como `[ESC]` e `[Key.down]`). A captura abaixo mostra o registro inicial da captura de teclas.

![Evidência inicial da captura de teclas](images/imagem1.png)

*Registro inicial demonstrando a captura de teclas durante o experimento.*

### 5.2. Execução em segundo plano
Em sistemas Windows, scripts com extensão `.pyw` são executados pelo interpretador `pythonw.exe` sem abrir uma janela de terminal visível. A captura abaixo ilustra o comportamento do keylogger rodando em segundo plano sem terminal habilitado.

![Keylogger em execução em segundo plano sem terminal](images/imagem2.png)

*Execução do experimento em segundo plano sem janela de console visível.*

### 5.3. Captura de teclado e envio por e-mail ([`keyloger_email.py`](keyloger_email.py))
O script `keyloger_email.py` implementa a captura de eventos de teclado com envio remoto:
- **Captura de teclas:** `keyboard.Listener(on_press=on_press)` monitora as teclas pressionadas. Caracteres comuns são concatenados à variável global `log` via `key.char`.
- **Tratamento de teclas especiais:** quando `key.char` gera `AttributeError`, o script trata:
  - `keyboard.Key.space` → adiciona `" "`
  - `keyboard.Key.enter` → adiciona `"\n"`
  - `keyboard.Key.backspace` → adiciona `"[<]"`
- **Envio periódico por e-mail:** a função `enviar_email()` verifica se `log` possui conteúdo; em caso positivo, monta um `MIMEText` com o assunto `"Dados capturados pelo keylogger"`, conecta-se ao servidor `smtp.gmail.com` na porta `587` com `starttls()`, realiza login e envia a mensagem, limpando `log` em seguida.
- **Agendamento contínuo:** ao final de `enviar_email()`, `Timer(60, enviar_email).start()` agenda a próxima verificação/envio após 60 segundos.

A imagem seguinte mostra a inicialização do script responsável pela captura e envio por e-mail.

![Inicialização do keylogger com envio por e-mail](images/imagem3.png)

*Início da execução de `keyloger_email.py` no ambiente controlado.*

Após o intervalo configurado, os dados acumulados são transmitidos via SMTP para a caixa de entrada configurada, conforme demonstrado na captura abaixo.

![Recebimento do e-mail com os dados capturados](images/imagem4.png)

*E-mail recebido contendo os registros capturados durante a simulação.*

---

## 6. Riscos e medidas de proteção

- **Riscos relacionados à captura de teclado:** um keylogger ativo sem autorização pode expor senhas, mensagens privadas, dados bancários e informações corporativas digitadas pelo usuário.
- **Proteção de credenciais:** utilizar gerenciadores de senhas (evitando digitação manual frequente) e ativar autenticação multifator (MFA/2FA) para reduzir o impacto caso uma senha seja comprometida.
- **Antivírus e monitoramento:** manter soluções de segurança atualizadas e monitorar processos em execução em segundo plano, especialmente scripts ou executáveis desconhecidos que acessem dispositivos de entrada ou realizem conexões de rede inesperadas.
- **Cuidados com permissões de aplicativos:** revisar permissões concedidas a programas e scripts no sistema operacional, evitando executar arquivos de origem não confiável.
- **Proteção da privacidade e dos dados pessoais:** evitar o armazenamento de credenciais em texto claro no código-fonte e manter boas práticas de higiene digital em dispositivos pessoais e corporativos.

---

## 7. Conclusão

O experimento demonstrou como eventos de teclado podem ser capturados e encaminhados por rede com poucas linhas de código em Python, evidenciando o risco direto que esse tipo de ameaça representa para a privacidade e a segurança de credenciais. A compreensão prática desse funcionamento reforça a importância do monitoramento de processos, do uso de autenticação multifator e da conscientização sobre a execução segura de arquivos.
