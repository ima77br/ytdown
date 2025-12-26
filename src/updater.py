"""
Módulo de atualização de ferramentas
Gerencia atualizações do yt-dlp e FFmpeg
"""

import os
import sys
import subprocess
import requests
import zipfile
import shutil
from pathlib import Path


class ToolUpdater:
    """Classe para atualizar ferramentas (yt-dlp e FFmpeg)"""

    def __init__(self, log_callback=None):
        """
        Inicializa o atualizador

        Args:
            log_callback: Função de callback para logs
        """
        self.log_callback = log_callback

        # Determinar diretório base
        if getattr(sys, 'frozen', False):
            # Executável empacotado
            self.base_path = Path(sys._MEIPASS)
            self.app_path = Path(sys.executable).parent
        else:
            # Desenvolvimento
            self.base_path = Path(__file__).parent.parent
            self.app_path = self.base_path

        self.ffmpeg_dir = self.app_path / "ffmpeg"

    def log(self, message, level="INFO"):
        """Log de mensagem"""
        if self.log_callback:
            self.log_callback(message, level)
        else:
            print(f"[{level}] {message}")

    def update_ytdlp(self):
        """
        Atualiza yt-dlp para a versão mais recente

        Returns:
            bool: True se sucesso, False caso contrário
        """
        try:
            self.log("Verificando atualizações do yt-dlp...", "INFO")

            # Atualizar via pip
            result = subprocess.run(
                [sys.executable, "-m", "pip", "install", "--upgrade", "yt-dlp"],
                capture_output=True,
                text=True
            )

            if result.returncode == 0:
                self.log("yt-dlp atualizado com sucesso!", "SUCCESS")

                # Verificar versão
                try:
                    version_result = subprocess.run(
                        [sys.executable, "-m", "yt_dlp", "--version"],
                        capture_output=True,
                        text=True
                    )
                    version = version_result.stdout.strip()
                    self.log(f"Versão atual do yt-dlp: {version}", "INFO")
                except:
                    pass

                return True
            else:
                self.log(f"Erro ao atualizar yt-dlp: {result.stderr}", "ERROR")
                return False

        except Exception as e:
            self.log(f"Erro ao atualizar yt-dlp: {str(e)}", "ERROR")
            return False

    def update_ffmpeg(self):
        """
        Atualiza FFmpeg para a versão mais recente

        Returns:
            bool: True se sucesso, False caso contrário
        """
        try:
            self.log("Verificando atualizações do FFmpeg...", "INFO")

            # URL do FFmpeg para Windows (build essentials)
            # Usando builds da gyan.dev (builds oficiais para Windows)
            ffmpeg_url = "https://www.gyan.dev/ffmpeg/builds/ffmpeg-release-essentials.zip"

            # Criar diretório temporário
            temp_dir = self.app_path / "temp_ffmpeg"
            temp_dir.mkdir(exist_ok=True)

            # Baixar FFmpeg
            self.log("Baixando FFmpeg...", "INFO")
            zip_path = temp_dir / "ffmpeg.zip"

            try:
                response = requests.get(ffmpeg_url, stream=True, timeout=30)
                response.raise_for_status()

                total_size = int(response.headers.get('content-length', 0))
                downloaded = 0

                with open(zip_path, 'wb') as f:
                    for chunk in response.iter_content(chunk_size=8192):
                        if chunk:
                            f.write(chunk)
                            downloaded += len(chunk)
                            if total_size > 0:
                                percent = (downloaded / total_size) * 100
                                self.log(f"Baixando FFmpeg: {percent:.1f}%", "INFO")

                self.log("Download do FFmpeg concluído", "SUCCESS")

            except Exception as e:
                self.log(f"Erro ao baixar FFmpeg: {str(e)}", "ERROR")
                shutil.rmtree(temp_dir, ignore_errors=True)
                return False

            # Extrair
            self.log("Extraindo FFmpeg...", "INFO")
            try:
                with zipfile.ZipFile(zip_path, 'r') as zip_ref:
                    zip_ref.extractall(temp_dir)

                # Encontrar pasta extraída
                extracted_dirs = [d for d in temp_dir.iterdir() if d.is_dir()]
                if not extracted_dirs:
                    self.log("Erro: pasta extraída não encontrada", "ERROR")
                    shutil.rmtree(temp_dir, ignore_errors=True)
                    return False

                extracted_dir = extracted_dirs[0]

                # Remover FFmpeg antigo se existir
                if self.ffmpeg_dir.exists():
                    self.log("Removendo versão antiga do FFmpeg...", "INFO")
                    shutil.rmtree(self.ffmpeg_dir, ignore_errors=True)

                # Mover nova versão
                shutil.move(str(extracted_dir), str(self.ffmpeg_dir))

                self.log("FFmpeg extraído com sucesso", "SUCCESS")

            except Exception as e:
                self.log(f"Erro ao extrair FFmpeg: {str(e)}", "ERROR")
                shutil.rmtree(temp_dir, ignore_errors=True)
                return False

            # Limpar
            shutil.rmtree(temp_dir, ignore_errors=True)

            # Verificar versão
            try:
                ffmpeg_exe = self.ffmpeg_dir / "bin" / "ffmpeg.exe"
                if ffmpeg_exe.exists():
                    result = subprocess.run(
                        [str(ffmpeg_exe), "-version"],
                        capture_output=True,
                        text=True
                    )
                    version_line = result.stdout.split('\n')[0]
                    self.log(f"Versão do FFmpeg: {version_line}", "INFO")
                else:
                    self.log("Aviso: ffmpeg.exe não encontrado", "WARNING")
            except:
                pass

            self.log("FFmpeg atualizado com sucesso!", "SUCCESS")
            return True

        except Exception as e:
            self.log(f"Erro ao atualizar FFmpeg: {str(e)}", "ERROR")
            return False

    def check_tools(self):
        """
        Verifica se as ferramentas estão instaladas

        Returns:
            dict: Status das ferramentas
        """
        status = {
            'ytdlp': False,
            'ffmpeg': False
        }

        # Verificar yt-dlp
        try:
            result = subprocess.run(
                [sys.executable, "-m", "yt_dlp", "--version"],
                capture_output=True,
                text=True
            )
            if result.returncode == 0:
                status['ytdlp'] = True
                status['ytdlp_version'] = result.stdout.strip()
        except:
            pass

        # Verificar FFmpeg
        ffmpeg_exe = self.ffmpeg_dir / "bin" / "ffmpeg.exe"
        if ffmpeg_exe.exists():
            try:
                result = subprocess.run(
                    [str(ffmpeg_exe), "-version"],
                    capture_output=True,
                    text=True
                )
                if result.returncode == 0:
                    status['ffmpeg'] = True
                    status['ffmpeg_version'] = result.stdout.split('\n')[0]
            except:
                pass

        return status
