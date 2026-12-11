from collections import defaultdict
import os
import re
import sys

# Padrão simplificado compatível com linhas típicas de autenticação (ex: sshd / PAM)
PADRAO_FALHA_IP = re.compile(r"Failed password for (?:invalid user )?(\S+) from (\d+\.\d+\.\d+\.\d+)")
PADRAO_SUCESSO_IP = re.compile(r"Accepted \S+ for (\S+) from (\d+\.\d+\.\d+\.\d+)")


def analisar_arquivo_log(caminho_log):
    falhas_por_ip = defaultdict(int)
    usuarios_por_ip = defaultdict(set)
    sucessos = []

    with open(caminho_log, "r", encoding="utf-8", errors="ignore") as f:
        for linha in f:
            match_falha = PADRAO_FALHA_IP.search(linha)
            if match_falha:
                usuario, ip = match_falha.groups()
                falhas_por_ip[ip] += 1
                usuarios_por_ip[ip].add(usuario)
                continue

            match_sucesso = PADRAO_SUCESSO_IP.search(linha)
            if match_sucesso:
                usuario, ip = match_sucesso.groups()
                sucessos.append((ip, usuario))

    print("\n=== Relatório de Triagem de Autenticação (Blue Team) ===")
    if not falhas_por_ip and not sucessos:
        print("Nenhum evento compatível encontrado no log analisado.")
        return

    for ip, total_falhas in sorted(falhas_por_ip.items(), key=lambda x: x[1], reverse=True):
        qtd_usuarios = len(usuarios_por_ip[ip])
        # Heurística simples: muitas falhas em poucos usuários sugere brute force;
        # vários usuários distintos com falhas sugere spraying/varredura.
        padrao = "Password Spraying / Enumeração" if qtd_usuarios >= 3 else "Brute Force Concentrado"
        alerta = " [ALERTA]" if total_falhas >= 5 else ""
        print(
            f"IP: {ip:<15} | Falhas: {total_falhas:<4} | "
            f"Usuários distintos: {qtd_usuarios:<3} | Indício: {padrao}{alerta}"
        )

    if sucessos:
        print("\nAcessos bem-sucedidos registrados no log:")
        for ip, usuario in sucessos:
            print(f"  - Usuário '{usuario}' a partir de {ip}")


def main():
    if len(sys.argv) < 2:
        print("Uso: python scripts/analisar_logs_auth.py <caminho_do_arquivo_de_log>")
        return

    caminho = sys.argv[1]
    if not os.path.exists(caminho):
        print(f"[ERRO] Arquivo não encontrado: {caminho}")
        return

    analisar_arquivo_log(caminho)


if __name__ == "__main__":
    main()
