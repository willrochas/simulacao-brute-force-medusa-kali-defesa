# Simulação de Ataques de Autenticação com Medusa em Kali Linux e Medidas de Defesa

## Visão Geral

Este projeto reúne anotações práticas, scripts de apoio e análise defensiva sobre ataques voltados à camada de autenticação e acesso em redes e aplicações:

- **Diferenças entre abordagens de ataque:** Brute Force tradicional, *Password Spraying* (poucas senhas comuns em várias contas para evitar bloqueio imediato) e *Credential Stuffing* (reutilização de credenciais vazadas de outros serviços).
- **Enumeração e testes de acesso:** Reconhecimento de serviços como **SMB** (`smbclient`) e testes automatizados de autenticação com **Medusa** em ambiente controlado.
- **Visão de Defesa (Blue Team):** Como identificar padrões anômalos de falha de login nos logs e aplicar controles para reduzir a superfície de ataque.

---

## Organização do Repositório

- `wordlists/`: Listas de exemplo (`usuarios_teste.txt` e `senhas_comuns_teste.txt`) para validação em laboratório.
- `scripts/gerar_wordlist_alvo.py`: Utilitário em Python para gerar combinações controladas a partir de palavras-chave e anos para cenários de teste autorizados.
- `scripts/analisar_logs_auth.py`: Script em Python para triagem de logs de autenticação, agrupando falhas por IP e diferenciando concentração em poucas contas de tentativas espalhadas por vários usuários.
- `comandos_laboratorio/roteiro_medusa_smb_ssh.sh`: Guia de comandos de referência para execução em rede interna de laboratório.

---

## Como Utilizar em Laboratório

1. Clone o repositório e acesse o diretório:
   ```bash
   git clone [https://github.com/SEU-USUARIO/simulacao-brute-force-medusa-kali-defesa.git](https://github.com/SEU-USUARIO/simulacao-brute-force-medusa-kali-defesa.git)
   cd simulacao-brute-force-medusa-kali-defesa

   Gere uma wordlist de teste local (opcional):

Bash
python3 scripts/gerar_wordlist_alvo.py
Consulte o roteiro de comandos para o seu ambiente virtualizado:

2. Bash
cat comandos_laboratorio/roteiro_medusa_smb_ssh.sh
Analise um arquivo de log de autenticação (exemplo):

3. Bash
python3 scripts/analisar_logs_auth.py /caminho/para/auth_teste.log

---

### 4. Texto para o Campo "Descrição" na Entrega do Projeto

Cole o link do seu repositório GitHub no campo **Repositório do projeto** e utilize o texto abaixo no campo **Descrição**:

> Projeto prático de laboratório focado na compreensão de ataques de autenticação — como Brute Force, Password Spraying e Credential Stuffing — utilizando Medusa e ferramentas de linha de comando em ambiente virtualizado (Kali Linux e alvo de laboratório), com ênfase em detecção e mitigação.
>
> **O que foi desenvolvido:**
> - **Base de testes e geração de wordlists:** Listas iniciais em `wordlists/` e script `gerar_wordlist_alvo.py` para montar variações controladas em cenários autorizados.
> - **Roteiro de laboratório (`roteiro_medusa_smb_ssh.sh`):** Referência estruturada para enumeração SMB (`smbclient`) e testes de autenticação com `Medusa` em rede isolada, mantendo baixa concorrência (`-t`) para estabilidade do ambiente.
> - **Análise defensiva (`analisar_logs_auth.py`):** Script em Python para inspeção de logs de autenticação, contabilizando falhas por endereço IP, mapeando quantidade de usuários distintos atingidos e apoiando a triagem de indícios de brute force ou spraying.
> - **Documentação de defesa no README:** Medidas práticas de proteção, incluindo rate limiting, MFA, endurecimento de SMB, higiene de senhas e monitoramento de logs.

*(Lembrete rápido: antes de enviar, troque `SEU-USUARIO` pelo seu usuário real do GitHub no `README.md` e confirme se o repositório está **Público** para que os avaliadores consigam acessar.)*
