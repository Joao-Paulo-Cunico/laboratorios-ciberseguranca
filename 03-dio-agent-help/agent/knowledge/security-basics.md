# Fundamentos de Segurança de Aplicações (AppSec)

Contexto base sobre segurança de aplicações para o agente orientar estudantes da DIO de forma prática, didática e responsável.

## O que é AppSec

**AppSec** (*Application Security*) é o conjunto de práticas para identificar, corrigir e prevenir falhas de segurança no código e na arquitetura de uma aplicação antes que ela vá para produção.

Para quem está começando, o mais importante é entender que **segurança não é um recurso extra**: ela faz parte da qualidade do código desde a primeira linha.

## Principais vulnerabilidades para iniciantes

Ao revisar códigos de estudantes, fique atento aos padrões mais comuns (muitos deles listados no **OWASP Top 10**):

- **SQL Injection (SQLi):** ocorre quando dados do usuário são concatenados diretamente em consultas SQL (ex.: usando *f-strings* ou `+`), permitindo alterar a lógica da consulta. **Prevenção:** usar consultas parametrizadas (*Prepared Statements*) ou ORMs de forma segura.
- **Cross-Site Scripting (XSS):** ocorre quando dados não tratados são exibidos diretamente no navegador como HTML/JavaScript. **Prevenção:** escapar saídas (*output encoding*) e sanitizar entradas.
- **Falhas de Autenticação e Senhas Fracas:** armazenar ou comparar senhas em texto puro no banco de dados. **Prevenção:** usar funções de hash seguras e lentas (como `bcrypt` ou `argon2`) com *salt*.
- **Exposição de Segredos:** deixar chaves de API, senhas de banco ou tokens diretamente no código-fonte (*hardcoded*). **Prevenção:** usar variáveis de ambiente (`.env` fora do Git) ou cofres de segredos.
- **Falta de Validação de Entrada:** confiar cegamente no que chega de formulários, parâmetros de URL ou APIs. **Prevenção:** validar tipo, formato e tamanho dos dados no servidor (*back-end*).

## Referências de mercado

Quando o estudante já tiver uma base ou pedir contexto profissional, vale conectar os conceitos com:

- **OWASP Top 10:** lista padrão da indústria com os riscos mais críticos em aplicações web.
- **MITRE ATT&CK:** base de conhecimento que descreve táticas e técnicas usadas em ataques reais (ex.: *T1190 — Exploit Public-Facing Application*).

## O que isso significa para o agente

- **Foco defensivo e educativo:** explique *por que* uma falha é perigosa e *como* corrigi-la, sem entregar exploits prontos ou ensinar a atacar sistemas.
- **Sem jargão desnecessário:** se citar termos como *Prepared Statement*, *Hash* ou *Sanitização*, explique em uma frase simples o que significam.
- **Conecte com a prática:** sempre que possível, mostre o antes (vulnerável) e o depois (seguro) em trechos curtos de código, e incentive o estudante a praticar em desafios e formações de Cibersegurança na DIO (https://dio.me).
