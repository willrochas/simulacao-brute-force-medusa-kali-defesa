#!/usr/bin/env bash
# Roteiro de referência para laboratório isolado (Kali Linux -> Alvo autorizado na rede interna).
# Substitua <IP_ALVO_LAB> pelo IP da sua VM de laboratório (ex: Metasploitable 2).

ALVO="<IP_ALVO_LAB>"

echo "1. Verificação básica de conectividade na rede do laboratório:"
echo "   ping -c 2 ${ALVO}"

echo "2. Enumeração de compartilhamentos SMB (sem credenciais / sessão nula ou usuário de teste):"
echo "   smbclient -L //${ALVO} -N"

echo "3. Teste de autenticação SMB com Medusa (com limitação de threads para não derrubar serviços de lab):"
echo "   medusa -h ${ALVO} -U wordlists/usuarios_teste.txt -P wordlists/senhas_comuns_teste.txt -M smbnt -t 2"

echo "4. Teste de autenticação SSH com Medusa (exemplo em porta padrão):"
echo "   medusa -h ${ALVO} -U wordlists/usuarios_teste.txt -P wordlists/senhas_comuns_teste.txt -M ssh -t 2"

echo "5. Após o teste, analise os logs de autenticação no alvo com o script em Python:"
echo "   python3 scripts/analisar_logs_auth.py /var/log/auth.log"
