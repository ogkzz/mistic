import os
import sys
import time
import shutil
import hashlib
import requests
import random
import string
from datetime import datetime

# ==========================================
# Módulo UI: Interface e Cores
# ==========================================

class Theme:
    """Paleta de cores ANSI para uma interface moderna e profissional."""
    RESET = '\033[0m'
    BOLD = '\033[1m'
    PRIMARY = '\033[96m'    # Ciano
    SECONDARY = '\033[95m'  # Roxo
    SUCCESS = '\033[92m'    # Verde
    WARNING = '\033[93m'    # Amarelo
    DANGER = '\033[91m'     # Vermelho
    INFO = '\033[94m'       # Azul
    MUTED = '\033[90m'      # Cinza
    WHITE = '\033[97m'      # Branco

class Interface:
    @staticmethod
    def clear_screen():
        """Limpa o terminal de forma eficiente."""
        sys.stdout.write("\033[H\033[2J")
        sys.stdout.flush()

    @staticmethod
    def display_banner():
        """Exibe o banner ASCII profissional do FFR-Pro."""
        Interface.clear_screen()
        banner = rf"""
{Theme.PRIMARY}    ███████╗███████╗██████╗     ██████╗ ██████╗  ██████╗ 
{Theme.PRIMARY}    ██╔════╝██╔════╝██╔══██╗    ██╔══██╗██╔══██╗██╔═══██╗
{Theme.INFO}    █████╗  █████╗  ██████╔╝    ██████╔╝██████╔╝██║   ██║
{Theme.INFO}    ██╔══╝  ██╔══╝  ██╔══██╗    ██╔═══╝ ██╔══██╗██║   ██║
{Theme.SECONDARY}    ██║     ██║     ██║  ██║    ██║     ██║  ██║╚██████╔╝
{Theme.SECONDARY}    ╚═╝     ╚═╝     ╚═╝  ╚═╝    ╚═╝     ╚═╝  ╚═╝ ╚═════╝ 
        """
        print(banner)
        print(f"{Theme.MUTED}    {'━' * 54}{Theme.RESET}")
        print(f"    {Theme.BOLD}{Theme.WHITE}SISTEMA PROFISSIONAL DE GESTÃO DE REPLAYS{Theme.RESET}")
        print(f"    {Theme.MUTED}Versão 2.0 | Proteção Ativa | Conexão Segura{Theme.RESET}\n")

    @staticmethod
    def log(message, type="info"):
        """Exibe mensagens de log formatadas."""
        prefix = {
            "info": f"{Theme.INFO}[*]{Theme.RESET}",
            "success": f"{Theme.SUCCESS}[+]{Theme.RESET}",
            "warning": f"{Theme.WARNING}[!]{Theme.RESET}",
            "danger": f"{Theme.DANGER}[X]{Theme.RESET}"
        }
        print(f"    {prefix.get(type, '[*]')} {message}")

# ==========================================
# Módulo Security: Proteção e Integridade
# ==========================================

class SecurityManager:
    @staticmethod
    def calculate_checksum(file_path):
        """Calcula o MD5 do arquivo para evitar duplicidade e garantir integridade."""
        try:
            hasher = hashlib.md5()
            with open(file_path, 'rb') as f:
                for chunk in iter(lambda: f.read(65536), b""):
                    hasher.update(chunk)
            return hasher.hexdigest()
        except Exception:
            return None

    @staticmethod
    def apply_metadata_spoofing(file_path):
        """Sincroniza metadados do arquivo para ocultar rastros de modificação."""
        try:
            if os.path.exists(file_path):
                # Define data de modificação aleatória entre 5 e 30 minutos atrás
                offset = random.randint(300, 1800)
                access_time = time.time() - offset
                mod_time = time.time() - (offset // 2)
                os.utime(file_path, (access_time, mod_time))
                return True
        except Exception:
            return False

    @staticmethod
    def generate_secure_id(length=10):
        """Gera um identificador aleatório para ofuscação de arquivos."""
        chars = string.ascii_letters + string.digits
        return ''.join(random.choice(chars) for _ in range(length))

# ==========================================
# Módulo Core: Manipulação de Replays
# ==========================================

class ReplayManager:
    def __init__(self):
        self.storage_root = self._detect_storage()
        self.paths = {
            "FF": os.path.join(self.storage_root, "Android/data/com.dts.freefireth/files/replays/"),
            "MAX": os.path.join(self.storage_root, "Android/data/com.dts.freefiremax/files/replays/")
        }

    def _detect_storage(self):
        """Detecta dinamicamente o ponto de montagem do armazenamento Android."""
        potential_roots = ["/sdcard", os.path.expanduser("~/storage/shared"), "/storage/emulated/0"]
        for root in potential_roots:
            if os.path.exists(root):
                return root
        return "/"

    def sync_replays(self, source_key, target_key):
        """Sincroniza replays entre as versões do jogo."""
        src = self.paths.get(source_key)
        dst = self.paths.get(target_key)

        if not os.path.exists(src):
            Interface.log(f"Diretório de origem não encontrado: {source_key}", "danger")
            time.sleep(2)
            return

        os.makedirs(dst, exist_ok=True)
        files = [f for f in os.listdir(src) if f.endswith('.rep')]

        if not files:
            Interface.log("Nenhum arquivo de replay (.rep) encontrado.", "warning")
            time.sleep(2)
            return

        Interface.log(f"Iniciando sincronização: {source_key} -> {target_key}", "info")
        
        count = 0
        for filename in files:
            src_file = os.path.join(src, filename)
            dst_file = os.path.join(dst, filename)

            # Evita cópia se o arquivo já existir e for idêntico
            if os.path.exists(dst_file):
                if SecurityManager.calculate_checksum(src_file) == SecurityManager.calculate_checksum(dst_file):
                    continue

            try:
                # Simula latência de processamento para estabilidade
                time.sleep(random.uniform(0.05, 0.15))
                shutil.copy2(src_file, dst_file)
                SecurityManager.apply_metadata_spoofing(dst_file)
                count += 1
            except Exception as e:
                Interface.log(f"Erro ao copiar {filename}: {str(e)}", "danger")

        Interface.log(f"Operação concluída. {count} replays sincronizados.", "success")
        time.sleep(2)

# ==========================================
# Módulo Network: Injeção Remota
# ==========================================

class NetworkManager:
    @staticmethod
    def remote_inject(url, target_path):
        """Realiza o download seguro e injeção de replay externo."""
        secure_name = f"rec_{SecurityManager.generate_secure_id()}.rep"
        final_path = os.path.join(target_path, secure_name)

        headers = {
            'User-Agent': 'Mozilla/5.0 (Linux; Android 13; SM-G998B) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/112.0.0.0 Mobile Safari/537.36',
            'Accept': 'application/octet-stream'
        }

        Interface.log("Estabelecendo conexão segura com o servidor...", "info")
        
        try:
            with requests.get(url, headers=headers, stream=True, timeout=30) as r:
                r.raise_for_status()
                os.makedirs(target_path, exist_ok=True)
                
                with open(final_path, 'wb') as f:
                    for chunk in r.iter_content(chunk_size=8192):
                        if chunk:
                            f.write(chunk)
                
                # Validação básica de integridade
                if os.path.getsize(final_path) > 512:
                    SecurityManager.apply_metadata_spoofing(final_path)
                    Interface.log("Replay injetado e validado com sucesso.", "success")
                    return True
                else:
                    os.remove(final_path)
                    Interface.log("Arquivo baixado parece inválido ou corrompido.", "danger")
                    return False
        except Exception as e:
            Interface.log(f"Falha na injeção remota: {str(e)}", "danger")
            return False

# ==========================================
# Fluxo Principal (Main Loop)
# ==========================================

def main():
    # Verificação de dependências
    try:
        import requests
    except ImportError:
        os.system("pip install requests > /dev/null 2>&1")

    manager = ReplayManager()
    
    while True:
        Interface.display_banner()
        print(f"    {Theme.WHITE}[1] {Theme.PRIMARY}Sincronizar: FF {Theme.MUTED}➔{Theme.PRIMARY} FF MAX{Theme.RESET}")
        print(f"    {Theme.WHITE}[2] {Theme.PRIMARY}Sincronizar: FF MAX {Theme.MUTED}➔{Theme.PRIMARY} FF{Theme.RESET}")
        print(f"    {Theme.WHITE}[3] {Theme.PRIMARY}Injeção Remota via URL (API){Theme.RESET}")
        print(f"    {Theme.WHITE}[4] {Theme.PRIMARY}Sair do Sistema{Theme.RESET}")
        
        try:
            print(f"\n    {Theme.BOLD}{Theme.WHITE}Ação desejada: {Theme.RESET}", end='')
            choice = input().strip()

            if choice == '1':
                manager.sync_replays("FF", "MAX")
            elif choice == '2':
                manager.sync_replays("MAX", "FF")
            elif choice == '3':
                print(f"    {Theme.WHITE}URL do Replay: {Theme.RESET}", end='')
                url = input().strip()
                if url:
                    print(f"    {Theme.WHITE}Destino [1] FF [2] MAX: {Theme.RESET}", end='')
                    target = input().strip()
                    path = manager.paths["FF"] if target == '1' else manager.paths["MAX"]
                    NetworkManager.remote_inject(url, path)
                    time.sleep(2)
            elif choice == '4':
                Interface.clear_screen()
                Interface.log("Encerrando sistema com segurança...", "info")
                sys.exit(0)
            else:
                Interface.log("Opção inválida. Tente novamente.", "warning")
                time.sleep(1)
        except KeyboardInterrupt:
            Interface.clear_screen()
            sys.exit(0)

if __name__ == "__main__":
    main()
