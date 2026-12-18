# Laboratório Prático: Testes de Autenticação com Kali Linux, Medusa e Metasploitable 2

Documentação de laboratório prático de cibersegurança realizado durante o curso da **DIO (Digital Innovation One)**, com foco na simulação de testes de autenticação (força bruta e *password spraying*) em ambiente virtualizado e controlado, além da análise de medidas de mitigação e prevenção.

> **Aviso de uso exclusivamente educacional e autorizado:** todas as atividades descritas neste repositório foram executadas em um ambiente de laboratório isolado (rede interna de máquinas virtuais), com finalidade estritamente acadêmica. Não utilize as técnicas aqui documentadas contra sistemas sem autorização prévia e formal.

---

## Sumário

- [1. Descrição do Laboratório](#1-descrição-do-laboratório)
- [2. Objetivos](#2-objetivos)
- [3. Ambiente e Ferramentas Utilizadas](#3-ambiente-e-ferramentas-utilizadas)
- [4. Topologia e Configuração Geral](#4-topologia-e-configuração-geral)
- [5. Desenvolvimento das Atividades](#5-desenvolvimento-das-atividades)
  - [Etapa 1 — Identificação da Rede e Descoberta de Dispositivos](#etapa-1--identificação-da-rede-e-descoberta-de-dispositivos)
  - [Etapa 2 — Criação de Listas de Usuários e Senhas](#etapa-2--criação-de-listas-de-usuários-e-senhas)
  - [Etapa 3 — Teste de Autenticação FTP com Medusa](#etapa-3--teste-de-autenticação-ftp-com-medusa)
  - [Etapa 4 — Teste de Autenticação HTTP com Medusa e DVWA](#etapa-4--teste-de-autenticação-http-com-medusa-e-dvwa)
  - [Etapa 5 — Enumeração e Testes SMB](#etapa-5--enumeração-e-testes-smb)
  - [Etapa 6 — Verificações no Metasploitable 2](#etapa-6--verificações-no-metasploitable-2)
- [6. Resultados Obtidos](#6-resultados-obtidos)
- [7. Medidas de Mitigação e Prevenção](#7-medidas-de-mitigação-e-prevenção)
- [8. Aprendizados Adquiridos](#8-aprendizados-adquiridos)
- [9. Conclusão](#9-conclusão)

---

## 1. Descrição do Laboratório

O laboratório consistiu na execução de testes de autenticação automatizados contra serviços intencionalmente vulneráveis hospedados em uma máquina virtual **Metasploitable 2**, a partir de uma máquina **Kali Linux**. Foram explorados três cenários principais:

1. **FTP:** teste de força bruta no serviço de transferência de arquivos e validação do acesso.
2. **HTTP (DVWA):** automação de tentativas de login em formulário web.
3. **SMB:** enumeração de informações do ambiente e execução de *password spraying* com o módulo `smbnt`.

---

## 2. Objetivos

- Compreender como funcionam ataques de força bruta e *password spraying* em diferentes protocolos e serviços (FTP, HTTP e SMB).
- Utilizar o **Nmap** para descoberta de hosts ativos em uma rede local virtualizada.
- Utilizar o **Medusa** para testar credenciais a partir de listas de usuários e senhas (*wordlists*).
- Validar os acessos obtidos de forma controlada.
- Identificar vulnerabilidades comuns de autenticação e propor medidas práticas de defesa e mitigação.

---

## 3. Ambiente e Ferramentas Utilizadas

### Máquinas Virtuais (VirtualBox)
- **Kali Linux:** máquina atacante/analista, responsável pela execução das ferramentas de varredura e testes de autenticação.
- **Metasploitable 2:** máquina alvo, configurada com serviços e aplicações vulneráveis para fins de treinamento.

### Ferramentas e Serviços
- **Nmap (v7.99):** descoberta de dispositivos ativos na rede.
- **Medusa (v2.3):** ferramenta modular de testes de autenticação em paralelo.
- **FTP:** serviço de transferência de arquivos testado na máquina alvo.
- **DVWA (Damn Vulnerable Web Application):** aplicação web vulnerável utilizada para demonstrar testes em formulários de login HTTP.
- **SMB:** serviço de compartilhamento de arquivos e autenticação em rede.
- **Ferramenta de enumeração Linux/SMB:** utilizada para coleta de informações do ambiente SMB (registrada nas anotações como `enum/linux`, equivalente ao `enum4linux`).

---

## 4. Topologia e Configuração Geral

As duas máquinas virtuais foram conectadas em uma rede interna isolada no VirtualBox (modo *Host-Only*), garantindo que todo o tráfego permanecesse restrito ao ambiente de laboratório:

| Máquina | Função | Endereço IP |
| :--- | :--- | :--- |
| **Kali Linux** | Origem dos testes | `192.168.56.102` |
| **Metasploitable 2** | Alvo dos testes | `192.168.56.101` |

---

## 5. Desenvolvimento das Atividades

### Etapa 1 — Identificação da Rede e Descoberta de Dispositivos

Inicialmente, foi verificada a configuração de rede da máquina Kali Linux para identificar a interface ativa e a faixa de endereços IP utilizada:

```bash
ifconfig
```

- **O que faz:** exibe as interfaces de rede configuradas. Na interface `eth0`, foi identificado o IP `192.168.56.102` com máscara `255.255.255.0`.

![Configuração de rede no Kali Linux](images/01-identificacao-rede-kali.png)
*Figura 1 — Verificação da interface `eth0` e do endereço IP `192.168.56.102` no Kali Linux.*

Em seguida, foi realizada a descoberta de hosts ativos na rede com o Nmap:

```bash
nmap -v 192.168.56.0/24
nmap -v -sn 192.168.56.100-120
```

- `-v`: ativa o modo verboso, exibindo mais detalhes durante a execução.
- `-sn`: realiza apenas a descoberta de hosts (*Ping Scan*), sem varredura de portas.
- `192.168.56.0/24` e `192.168.56.100-120`: definem a sub-rede e o intervalo de IPs analisados.

A varredura identificou os hosts ativos na rede, destacando o alvo `192.168.56.101` (com interface virtual Oracle VirtualBox).

![Descoberta de dispositivos com Nmap](images/02-descoberta-dispositivos-nmap.png)
*Figura 2 — Varredura de hosts ativos na sub-rede `192.168.56.100-120` com o Nmap.*

Também foram utilizados comandos auxiliares de terminal durante a navegação e organização:

```bash
clear
ls
```

---

### Etapa 2 — Criação de Listas de Usuários e Senhas

Para os testes nos serviços FTP e HTTP, foram criadas duas *wordlists* simples no Kali Linux:

```bash
echo -e "user\nmsfadmin\nadmin\nroot" > users.txt
echo -e "123456\npassword\nqwerty\nmsfadmin" > pass.txt
```

- `echo -e`: interpreta caracteres de escape como `\n` (quebra de linha).
- `>`: redireciona a saída para os arquivos `users.txt` e `pass.txt`.

---

### Etapa 3 — Teste de Autenticação FTP com Medusa

Com as listas criadas, foi executado o Medusa utilizando o módulo FTP contra o IP `192.168.56.101`:

```bash
medusa -h 192.168.56.101 -U users.txt -P pass.txt -M ftp -t 6
```

- `-h 192.168.56.101`: define o host de destino.
- `-U users.txt`: informa o arquivo com a lista de usuários.
- `-P pass.txt`: informa o arquivo com a lista de senhas.
- `-M ftp`: seleciona o módulo de autenticação FTP (também observado nos prints como `-Mftp`).
- `-t 6`: define 6 *threads* simultâneas para agilizar os testes.

O teste identificou uma combinação válida de credenciais (`[SUCCESS]`), omitida aqui por boas práticas de documentação.

![Teste de autenticação FTP com Medusa](images/03-teste-autenticacao-ftp.png)
*Figura 3 — Execução do Medusa com o módulo FTP contra o host `192.168.56.101`.*

Após a identificação da credencial, foi realizada a conexão manual ao serviço FTP para validar o acesso e verificar o diretório atual:

```bash
ftp 192.168.56.101
pwd
```

---

### Etapa 4 — Teste de Autenticação HTTP com Medusa e DVWA

Antes de iniciar o teste automatizado, a aplicação **DVWA** foi acessada pelo navegador no endereço `http://192.168.56.101/dvwa/login.php` para observar a estrutura do formulário de autenticação:

- Página de login: `/dvwa/login.php`
- Campo de usuário: `username`
- Campo de senha: `password`
- Botão de envio: `Login`
- Mensagem exibida em caso de erro: `Login failed`

![Tela de login do DVWA](images/04-login-dvwa.png)
*Figura 4 — Formulário de autenticação da aplicação DVWA acessado pelo navegador.*

Em seguida, o Medusa foi executado com o módulo HTTP para testar as credenciais das listas `users.txt` e `pass.txt`:

```bash
medusa -h 192.168.56.101 -U users.txt -P pass.txt -M http -m PAGE:'/dvwa/login.php' -m FORM:'username=^USER^&password=^PASS^&Login=Login' -m 'FAIL=Login failed' -t 6
```

- `-M http`: seleciona o módulo HTTP do Medusa.
- `-m PAGE:'/dvwa/login.php'`: define o caminho da página de login.
- `-m FORM:'username=^USER^&password=^PASS^&Login=Login'`: especifica os parâmetros do formulário, onde `^USER^` e `^PASS^` são substituídos dinamicamente pelos valores das listas.
- `-m 'FAIL=Login failed'`: define a string que indica falha na autenticação.
- `-t 6`: define o número de *threads* simultâneas.

O Medusa identificou credenciais válidas para acesso à aplicação.

![Teste HTTP com Medusa no DVWA](images/05-teste-autenticacao-http.png)
*Figura 5 — Teste automatizado de autenticação HTTP com o Medusa no formulário do DVWA.*

Com uma das credenciais válidas obtidas, foi realizado o login no navegador, confirmando o acesso ao painel inicial do DVWA.

![Acesso confirmado ao DVWA após teste](images/06-acesso-dvwa.png)
*Figura 6 — Painel inicial do DVWA após login com credencial válida.*

---

### Etapa 5 — Enumeração e Testes SMB

Nesta etapa, foram executados procedimentos orientados pelo professor durante a aula, utilizando arquivos de apoio fornecidos para a atividade (`smb_users.txt` e `senhas_spray.txt`).

Primeiro, foi realizada a enumeração de informações do ambiente Linux/SMB e o registro da saída em arquivo para leitura posterior:

```bash
enum/linux 192.168.56.101 | tee enum4_output.txt
less enum4_output.txt
```

- `| tee enum4_output.txt`: exibe a saída no terminal e salva simultaneamente no arquivo `enum4_output.txt`.
- `less enum4_output.txt`: permite visualizar o conteúdo do arquivo de forma paginada.

> **Nota:** o comando acima foi transcrito conforme as anotações da aula (`enum/linux`, referente à ferramenta de enumeração SMB/Linux).

Na sequência, foi executado o teste de *password spraying* com o módulo `smbnt` do Medusa:

```bash
medusa -h 192.168.56.101 -U smb_users.txt -P senhas_spray.txt -M smbnt -t 2 -T 50
```

- `-M smbnt`: seleciona o módulo de autenticação SMB/NTLM.
- `-t 2`: define 2 *threads* por host.
- `-T 50`: define até 50 conexões/hosts simultâneos configurados na execução.

O teste foi concluído com êxito, identificando acesso válido ao compartilhamento administrativo (`ADMIN$ - Access Allowed`).

![Teste SMB com Medusa](images/07-teste-autenticacao-smb.png)
*Figura 7 — Execução do Medusa com o módulo `smbnt` no cenário de password spraying.*

---

### Etapa 6 — Verificações no Metasploitable 2

Na máquina virtual de destino (Metasploitable 2), foram executados comandos básicos para conferência da interface de rede e limpeza do terminal:

```bash
ip a
clear
```

- `ip a`: exibe os endereços IP e interfaces configuradas na máquina alvo.

---

## 6. Resultados Obtidos

| Cenário | Alvo / Serviço | Resultado |
| :--- | :--- | :--- |
| **Descoberta de Rede** | `192.168.56.0/24` | Identificação da máquina alvo (`192.168.56.101`) e da máquina atacante (`192.168.56.102`). |
| **Força Bruta FTP** | `192.168.56.101` (FTP) | Credenciais válidas identificadas pelo Medusa e conexão FTP estabelecida. |
| **Força Bruta HTTP** | `192.168.56.101` (DVWA) | Credenciais válidas identificadas no formulário `/dvwa/login.php` e acesso confirmado no navegador. |
| **Enumeração e Spraying SMB** | `192.168.56.101` (SMB) | Enumeração executada e acesso válido identificado pelo módulo `smbnt`. |

---

## 7. Medidas de Mitigação e Prevenção

Os testes realizados demonstram como credenciais fracas e serviços sem proteção contra múltiplas tentativas facilitam o comprometimento de sistemas. Para mitigar esses riscos em ambientes reais, recomenda-se:

- **Senhas fortes e exclusivas:** evitar senhas padrão, curtas ou previsíveis (como `123456`, `password`, `admin`), adotando políticas de complexidade e gerenciamento seguro de credenciais.
- **Limitação de tentativas (*Rate Limiting*):** restringir a quantidade de tentativas de login por minuto a partir de um mesmo IP ou usuário.
- **Bloqueio temporário de contas (*Account Lockout*):** implementar bloqueio progressivo ou temporário após determinado número de falhas consecutivas.
- **Monitoramento e alertas:** centralizar logs de autenticação (FTP, Web, SMB) e configurar alertas para detectar picos de falhas ou padrões de *password spraying*.
- **Desativação de serviços desnecessários:** manter ativos apenas os serviços estritamente necessários para a operação do sistema.
- **Restrição de acesso a FTP e SMB:** limitar o acesso a esses serviços por meio de regras de firewall, VPNs ou listas de controle de acesso (ACLs), evitando exposição direta.
- **Uso de protocolos seguros:** substituir protocolos em texto claro (como FTP e HTTP sem criptografia) por alternativas seguras (como SFTP/FTPS e HTTPS).
- **Proteção de formulários web:** utilizar tokens anti-CSRF, CAPTCHA após falhas repetidas e *headers* de segurança adequados.
- **Autenticação Multifator (MFA):** exigir um segundo fator de autenticação sempre que disponível, reduzindo drasticamente o impacto de credenciais comprometidas.

---

## 8. Aprendizados Adquiridos

Este laboratório foi uma excelente oportunidade para conhecer na prática uma área da cibersegurança que eu ainda não havia explorado de forma aplicada. Logo no início, foi muito interessante entender como funciona a descoberta de dispositivos em uma rede e utilizar o Nmap para identificar as máquinas ativas no ambiente virtualizado antes de iniciar qualquer teste.

Também pude conhecer melhor a ferramenta Medusa e observar como ela é parametrizada para realizar auditorias de autenticação em diferentes protocolos. Acompanhar os testes nos serviços FTP, na aplicação web DVWA e no protocolo SMB ajudou a perceber, de maneira clara, as diferenças entre cada cenário — desde a validação de um login em um serviço de arquivos até o preenchimento automatizado de formulários web e o uso de password spraying.

Outro ponto marcante foi ver na prática como combinações de credenciais fracas ou previsíveis podem comprometer serviços inteiros em poucos segundos. Isso reforçou bastante a importância de adotar senhas fortes e exclusivas, além de implementar mecanismos de proteção contra tentativas repetidas de autenticação.

De modo geral, considero que foi uma experiência muito interessante, pois consegui relacionar conhecimentos de redes e sistemas operacionais com situações práticas de segurança da informação. A atividade despertou ainda mais meu interesse em aprofundar meus conhecimentos nessa área e explorar outras ferramentas e técnicas utilizadas tanto na identificação de vulnerabilidades quanto na proteção de sistemas.

---

## 9. Conclusão

A realização deste laboratório permitiu conhecer melhor ferramentas amplamente utilizadas na área de cibersegurança e compreender, na prática, algumas das formas pelas quais serviços e aplicações podem ficar vulneráveis a tentativas de autenticação. Documentar cada etapa também ajudou a consolidar o raciocínio técnico por trás dos testes e das medidas de defesa correspondentes.

Com essa experiência, ficou ainda mais evidente a necessidade de proteger ambientes contra acessos indevidos, aumentando meu interesse em continuar estudando segurança da informação, redes de computadores e mecanismos de proteção.
