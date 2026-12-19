# Fundamentos de Segurança da Informação

Conhecimento de base para a skill `vulnerability-analysis` e para conversas sobre cibersegurança.

## Princípios de Segurança (Tríade CIA)

### Confidencialidade

Garantir que apenas pessoas ou sistemas autorizados tenham acesso às informações.

### Integridade

Garantir que as informações não sejam alteradas, corrompidas ou excluídas indevidamente.

### Disponibilidade

Garantir que sistemas, dados e serviços continuem funcionando e acessíveis quando necessários.

## Conceitos essenciais

### Vulnerabilidade

Uma vulnerabilidade é uma falha, fraqueza ou erro de configuração em um sistema, aplicação ou processo que pode causar comportamentos indesejados ou comprometer a segurança.

### Ameaça

Uma ameaça representa qualquer agente, evento ou circunstância que pode explorar uma vulnerabilidade existente.

### Risco

Risco é a combinação entre:

- **probabilidade** — chance de uma ameaça explorar uma vulnerabilidade;
- **impacto** — dano causado ao sistema, aos dados ou ao negócio caso a exploração ocorra.

A **severidade** resume essa combinação no contexto real (laboratório, rede interna ou produção).

## Boas práticas defensivas

- **Princípio do Menor Privilégio:** conceda apenas as permissões mínimas necessárias para cada usuário, serviço ou processo executar sua função.
- **Validação e sanitização de entradas:** nunca confie em dados vindos de fontes externas; valide tipo, formato e tamanho antes de processá-los.
- **Consultas parametrizadas:** nunca monte SQL (ou outros comandos) concatenando entrada do usuário; use parâmetros preparados.
- **Proteção de credenciais e segredos:** não armazene senhas, chaves de API ou tokens em texto puro no código; use hash adequado para senhas e variáveis de ambiente ou cofres para segredos.
- **Criptografia:** proteja dados sensíveis em trânsito (HTTPS/TLS) e em repouso quando necessário.
- **Manutenção e atualizações:** mantenha bibliotecas, frameworks e sistemas operacionais atualizados para corrigir vulnerabilidades conhecidas.
- **Tratamento seguro de erros e logs:** evite expor detalhes internos (stack traces) ao usuário final e registre eventos críticos de segurança para auditoria.

## Referência rápida MITRE ATT&CK (exemplos)

| Técnica | ID | Uso típico na análise |
|---------|-----|------------------------|
| Exploit Public-Facing Application | T1190 | SQL Injection e outras falhas em apps expostos |
| Valid Accounts | T1078 | Uso de credenciais legítimas obtidas de forma indevida |
| Brute Force | T1110 | Tentativas repetidas de senha sem proteção adequada |

Cite a técnica só quando ajudar o estudante a conectar a falha a um catálogo conhecido; não transforme a resposta em lista de ataques.
