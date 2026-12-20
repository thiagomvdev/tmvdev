# Simulação Educacional de Malwares: Ransomware e Keylogger

> ⚠️ **Aviso:** Este repositório tem fins exclusivamente educacionais, desenvolvido como parte de um desafio de formação em cibersegurança. Ele **não contém código operacional de ataque** (sem criptografia destrutiva de arquivos reais, sem nota de resgate funcional, sem captura real de teclado do sistema ou exfiltração de dados). O objetivo é documentar o funcionamento conceitual dessas ameaças e, principalmente, as estratégias de defesa contra elas.

## Sumário

1. [Introdução](#introdução)
2. [Ransomware: Conceito e Funcionamento](#ransomware-conceito-e-funcionamento)
3. [Keylogger: Conceito e Funcionamento](#keylogger-conceito-e-funcionamento)
4. [Vetores de Ataque e Engenharia Social](#vetores-de-ataque-e-engenharia-social)
5. [Estratégias de Defesa e Prevenção](#estratégias-de-defesa-e-prevenção)
6. [Reflexões e Aprendizados](#reflexões-e-aprendizados)
7. [Referências](#referências)

---

## Introdução

Ransomware e keyloggers estão entre as famílias de malware mais comuns e financeiramente danosas em uso atualmente. Compreender seu funcionamento interno — sem construir ou distribuir versões funcionais — é essencial para profissionais de segurança, administradores de sistemas e desenvolvedores que precisam projetar defesas eficazes.

Este documento explica os princípios técnicos por trás dessas ameaças e organiza um conjunto de práticas de defesa em profundidade (*defense in depth*) aplicáveis tanto a usuários individuais quanto a organizações.

---

## Ransomware: Conceito e Funcionamento

### O que é

Ransomware é uma categoria de malware que torna dados ou sistemas inacessíveis — tipicamente através de criptografia — e exige pagamento (o "resgate") para restaurar o acesso.

### Ciclo de vida típico de um ataque

1. **Acesso inicial**: phishing, exploração de vulnerabilidades expostas (RDP mal configurado, VPNs desatualizadas), ou compra de acesso de corretores de acesso inicial (*Initial Access Brokers*).
2. **Execução e persistência**: o payload é executado e estabelece mecanismos para sobreviver a reinicializações (chaves de registro, tarefas agendadas, serviços).
3. **Reconhecimento e movimento lateral**: o atacante mapeia a rede, identifica servidores de backup e dados críticos, e se propaga para outras máquinas.
4. **Escalonamento de privilégios**: busca-se obter privilégios administrativos para desabilitar defesas (antivírus, EDR) e acessar mais arquivos.
5. **Exfiltração de dados** (dupla extorsão): em ataques modernos, dados são roubados *antes* da criptografia, permitindo ameaça de vazamento público mesmo que a vítima tenha backups.
6. **Criptografia em massa**: arquivos são cifrados — geralmente com um esquema híbrido (uma chave simétrica rápida, como AES, por arquivo, protegida por uma chave assimétrica, como RSA, cuja chave privada fica apenas com o atacante).
7. **Nota de resgate e cobrança**: instruções de pagamento (geralmente em criptomoeda) são deixadas nos diretórios afetados.

### Por que o esquema híbrido de criptografia é usado

- Algoritmos simétricos (AES) são rápidos o suficiente para cifrar grandes volumes de dados.
- A chave simétrica, porém, precisa ser protegida — por isso ela é cifrada com uma chave pública assimétrica (RSA/ECC) cuja chave privada correspondente só existe com o atacante.
- Isso impede que a vítima recupere os arquivos mesmo analisando o malware, a menos que a chave privada seja recuperada ou vazada (o que já ocorreu em alguns casos históricos, permitindo ferramentas de decriptação gratuitas).

### Por que backups e shadow copies são alvo

Ransomwares modernos frequentemente tentam excluir cópias de sombra do Windows (`vssadmin delete shadows`) e localizar/corromper backups acessíveis pela rede — justamente porque backups são a principal forma de recuperação sem pagar o resgate.

---

## Keylogger: Conceito e Funcionamento

### O que é

Um keylogger é um software (ou hardware) que registra as teclas pressionadas em um dispositivo, com o objetivo de capturar informações sensíveis como senhas, mensagens e dados financeiros.

### Técnicas comuns de captura (nível conceitual)

- **Hooking de API em nível de usuário**: o malware se registra no sistema operacional para receber notificações de eventos de teclado antes (ou em paralelo) da aplicação de destino.
- **Polling do estado do teclado**: verificação periódica de quais teclas estão pressionadas no momento, sem depender de hooks de evento.
- **Drivers em nível de kernel**: técnicas mais sofisticadas operam abaixo do sistema operacional, dificultando a detecção por softwares de segurança que rodam em user-space.
- **Captura de formulários/clipboard**: variantes modernas combinam captura de teclas com registro de área de transferência e capturas de tela, ampliando a superfície de dados roubados.

### Por que esses malwares buscam ser "furtivos"

- Evitar processos visíveis no Gerenciador de Tarefas.
- Mascarar nomes de arquivos e processos como componentes legítimos do sistema.
- Minimizar atividade de rede perceptível, agrupando e enviando dados capturados em lotes, em vez de continuamente.
- Tentar desabilitar ou evadir soluções de antivírus/EDR.

### Exfiltração de dados capturados

Keyloggers reais tipicamente enviam os dados capturados para um servidor controlado pelo atacante (via e-mail, HTTP, FTP ou protocolos C2 customizados). Essa etapa é a mais sensível do ponto de vista técnico e legal, e por isso **não é implementada neste repositório**.

---

## Vetores de Ataque e Engenharia Social

A maioria das infecções por ransomware e keylogger não depende de exploração técnica sofisticada, mas de fatores humanos:

- **Phishing e spear-phishing**: e-mails que induzem a vítima a abrir anexos maliciosos ou clicar em links.
- **Malvertising**: anúncios maliciosos que redirecionam para páginas de exploração.
- **Downloads de software pirata ou cracks**: fonte extremamente comum de infecção, já que o usuário desabilita voluntariamente proteções para executar o arquivo.
- **Credenciais fracas ou reutilizadas**: permitem acesso direto via RDP/VPN sem necessidade de malware inicial.
- **Dispositivos USB desconhecidos**: ainda usados em ataques direcionados.

A engenharia social explora confiança, urgência e falta de atenção — por isso a conscientização do usuário é uma camada de defesa tão importante quanto controles técnicos.

---

## Estratégias de Defesa e Prevenção

### Defesa em profundidade (visão geral)

Nenhuma camada isolada é suficiente. A defesa eficaz combina controles técnicos, processuais e humanos.

### 1. Backup e recuperação

- Regra **3-2-1**: 3 cópias dos dados, em 2 mídias diferentes, com 1 cópia offline/imutável (air-gapped ou com *object lock*).
- Testar regularmente a restauração dos backups — um backup não testado é uma suposição, não uma garantia.
- Isolar backups da rede de produção para que não sejam alvo do mesmo ataque.

### 2. Controles técnicos preventivos

- **Antivírus / EDR (Endpoint Detection and Response)**: detecção baseada em assinatura e em comportamento (ex.: processos cifrando grandes volumes de arquivos rapidamente).
- **Firewall e segmentação de rede**: limitar movimento lateral, separando redes administrativas de redes de usuários.
- **Princípio do menor privilégio**: usuários e serviços devem operar com o mínimo de permissões necessárias — reduz o raio de impacto de uma conta comprometida.
- **Patch management**: atualização regular de sistemas operacionais e aplicações para eliminar vulnerabilidades conhecidas exploradas por ransomware.
- **MFA (autenticação multifator)**: mitigação crítica contra uso de credenciais roubadas, especialmente em RDP e VPN.
- **Desabilitar macros não assinadas** em documentos do Office, vetor clássico de entrega de payloads.

### 3. Detecção e resposta

- **Monitoramento de comportamento anômalo**: picos de I/O em disco, renomeação em massa de arquivos, tentativas de exclusão de shadow copies.
- **Honeytokens/honeyfiles**: arquivos-isca que, se acessados ou modificados, disparam alertas precoces de atividade maliciosa.
- **Plano de resposta a incidentes (IR)**: processo documentado e testado (via simulações/*tabletop exercises*) para isolar sistemas comprometidos rapidamente.

### 4. Sandboxing e ambientes controlados

- Execução de anexos e arquivos suspeitos em ambientes isolados (sandboxes) antes de permitir acesso ao ambiente de produção.
- Uso de máquinas virtuais descartáveis para análise de artefatos suspeitos — exatamente o tipo de ambiente controlado usado para estudar este tema de forma segura.

### 5. Conscientização do usuário

- Treinamentos periódicos sobre identificação de phishing (remetente, urgência artificial, links suspeitos).
- Simulações internas de phishing para medir e melhorar a resposta dos colaboradores.
- Canal claro para reportar e-mails suspeitos sem medo de punição — incentiva o reporte em vez do silêncio.

### 6. Postura em relação ao pagamento de resgate

Órgãos de segurança (como CISA, FBI) recomendam **não pagar o resgate**:
- Não há garantia de que os dados serão restaurados ou de que não vazarão de qualquer forma.
- O pagamento financia e incentiva novos ataques.
- Pode haver implicações legais em certas jurisdições, dependendo do grupo atacante (sanções).

---

## Reflexões e Aprendizados

Ao estudar o funcionamento de ransomware e keyloggers, alguns pontos de destaque:

- **O elo mais fraco raramente é a criptografia em si** — é o acesso inicial, quase sempre viabilizado por falha humana ou configuração insegura.
- **Backup não é opcional**: é a diferença entre um incidente administrável e uma perda catastrófica de dados.
- **Detecção comportamental supera detecção por assinatura** em ameaças modernas, já que variantes de ransomware mudam constantemente seus hashes/assinaturas, mas mantêm padrões de comportamento (ex.: cifrar milhares de arquivos em minutos).
- **A ética na pesquisa de segurança importa**: existe uma linha clara entre entender uma ameaça para se defender dela e construir uma ferramenta capaz de causar dano real. Este projeto foi deliberadamente limitado a conceitos e defesas por essa razão.

---

## Referências

- CISA — StopRansomware.gov
- NIST SP 1800-11: *Data Integrity: Recovering from Ransomware and Other Destructive Events*
- OWASP — Ransomware Prevention Cheat Sheet
- ENISA Threat Landscape Reports

---

*Projeto desenvolvido para fins educacionais como parte de um desafio de formação em cibersegurança. Nenhum código neste repositório deve ser utilizado fora de ambientes controlados e autorizados.*
