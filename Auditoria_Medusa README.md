# Auditoria de Autenticação com Kali Linux e Medusa

## 1. Sobre o projeto

Este projeto apresenta uma auditoria prática de mecanismos de autenticação utilizando Kali Linux, Medusa, Metasploitable 2 e DVWA.

O objetivo é estudar vulnerabilidades relacionadas à autenticação, reproduzir cenários controlados de força bruta e password spraying e analisar mecanismos de proteção contra tentativas não autorizadas.

Todos os testes são realizados em ambiente virtual isolado, utilizando máquinas próprias e credenciais fictícias.

## 2. Objetivos

- Compreender ataques de força bruta.
- Estudar password spraying.
- Utilizar o Medusa para auditoria de autenticação.
- Identificar serviços FTP e SMB.
- Avaliar mecanismos de autenticação web.
- Documentar vulnerabilidades.
- Propor medidas de mitigação.

## 3. Tecnologias utilizadas

| Tecnologia | Finalidade |
|---|---|
| Kali Linux | Ambiente de auditoria |
| Medusa | Testes de autenticação |
| Metasploitable 2 | Máquina vulnerável |
| DVWA | Aplicação web vulnerável |
| VirtualBox | Virtualização |
| Nmap | Reconhecimento de serviços |
| Burp Suite | Análise de requisições HTTP |
| enum4linux-ng | Enumeração SMB |
| GitHub | Versionamento e portfólio |

## 4. Arquitetura do laboratório

O ambiente é composto por duas máquinas virtuais principais:

- Kali Linux: máquina utilizada para auditoria.
- Metasploitable 2: máquina utilizada como alvo controlado.

A comunicação ocorre por meio de uma rede Host-only do VirtualBox.

O DVWA é utilizado para os testes de autenticação web.

## 5. Cenários avaliados

### 5.1. FTP

Identificação do serviço FTP, criação de uma wordlist controlada e auditoria de autenticação utilizando Medusa.

### 5.2. DVWA

Avaliação de um formulário de autenticação com automação controlada de requisições HTTP e análise dos mecanismos de proteção.

### 5.3. SMB

Identificação do serviço SMB, enumeração de informações disponibilizadas pelo serviço e estudo de password spraying em contas fictícias.

## 6. Análise de segurança

Os testes buscam identificar:

- Senhas fracas.
- Ausência de limitação de tentativas.
- Exposição de informações.
- Falhas de autenticação.
- Ausência de mecanismos de monitoramento.

## 7. Medidas de mitigação

- Implementação de autenticação multifator.
- Políticas de senhas fortes.
- Limitação de tentativas de autenticação.
- Monitoramento de eventos.
- Restrição de serviços desnecessários.
- Utilização de protocolos criptografados.
- Desativação de versões inseguras do SMB.

## 8. Evidências

As capturas de tela e os resultados dos testes estão organizados nos diretórios `images/` e `results/`.

## 9. Conclusão

O projeto demonstra, em ambiente controlado, como mecanismos de autenticação podem ser comprometidos quando não existem controles adequados de segurança.

A atividade permitiu estudar ferramentas de auditoria, compreender diferentes estratégias de tentativa de credenciais e identificar medidas preventivas aplicáveis a ambientes corporativos.

## 10. Aviso legal

Este projeto possui finalidade exclusivamente educacional.

Todas as atividades devem ser executadas somente em ambientes próprios ou com autorização expressa.

Não utilize as técnicas apresentadas contra sistemas de terceiros sem autorização.
