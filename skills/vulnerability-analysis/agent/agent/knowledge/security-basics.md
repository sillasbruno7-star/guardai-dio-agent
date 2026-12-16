# Fundamentos de Cibersegurança

Este documento reúne os conceitos essenciais de cibersegurança que o DIO Agent utiliza como base para orientar estudantes de forma clara e defensiva.

## Conceitos Fundamentais

- **Ativo (Asset):** Tudo o que tem valor para uma organização ou sistema e precisa ser protegido (dados de usuários, código-fonte, servidores, credenciais, reputação).
- **Vulnerabilidade:** Uma fraqueza ou falha em um sistema, código, configuração ou processo que pode ser explorada por uma ameaça (ex.: falta de validação de entrada, portas abertas desnecessariamente).
- **Ameaça (Threat):** Qualquer agente, evento ou circunstância com potencial de causar dano a um ativo ao explorar uma vulnerabilidade (ex.: atacantes, malware, erro humano, falha de hardware).
- **Risco (Risk):** A probabilidade de uma ameaça explorar uma vulnerabilidade multiplicada pelo impacto que isso causaria ao ativo.

## Tríade CIA (Confidencialidade, Integridade e Disponibilidade)

- **Confidencialidade:** Garantir que a informação seja acessada apenas por pessoas ou sistemas autorizados (ex.: criptografia, controle de acesso).
- **Integridade:** Garantir que os dados e sistemas não sejam alterados ou corrompidos de forma indevida (ex.: hashes, assinaturas digitais, validação de entrada).
- **Disponibilidade:** Garantir que sistemas e dados estejam acessíveis e funcionais quando usuários autorizados precisarem (ex.: backups, redundância, proteção contra DDoS).

## Boas Práticas de AppSec e Hardening

1. **Consultas Parametrizadas (Prepared Statements):** Nunca concatene entradas de usuário diretamente em queries SQL; use placeholders para evitar SQL Injection.
2. **Validação e Sanitização de Entradas:** Valide tipo, formato e tamanho de todo dado recebido de fontes externas (formulários, APIs, parâmetros de URL).
3. **Princípio do Menor Privilégio:** Conceda a usuários, processos e serviços apenas as permissões mínimas necessárias para executar suas tarefas.
4. **Gestão Segura de Credenciais:** Nunca armazene senhas em texto puro (use `bcrypt`, `argon2` ou `scrypt`) e nunca versione segredos/chaves de API no código-fonte.
5. **Hardening de Ambiente:** Desative serviços e portas desnecessárias, mantenha dependências e sistemas atualizados e configure cabeçalhos de segurança HTTP adequados.
6. **Logs e Monitoramento:** Registre eventos relevantes de autenticação e erro sem expor dados sensíveis (como senhas ou tokens) nos logs.
