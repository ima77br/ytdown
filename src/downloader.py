"""
Módulo de download do YouTube
Gerencia downloads de vídeos e playlists usando yt-dlp
"""

import os
import sys
from pathlib import Path
import yt_dlp


class YouTubeDownloader:
    """Classe para gerenciar downloads do YouTube"""

    def __init__(self, output_dir, progress_callback=None, log_callback=None):
        """
        Inicializa o downloader

        Args:
            output_dir: Diretório de saída para downloads
            progress_callback: Função de callback para progresso
            log_callback: Função de callback para logs
        """
        self.output_dir = Path(output_dir)
        self.output_dir.mkdir(parents=True, exist_ok=True)
        self.progress_callback = progress_callback
        self.log_callback = log_callback

        # FFmpeg path (bundled)
        if getattr(sys, 'frozen', False):
            # Executável empacotado
            base_path = Path(sys._MEIPASS)
        else:
            # Desenvolvimento
            base_path = Path(__file__).parent.parent

        self.ffmpeg_location = str(base_path / "ffmpeg" / "bin")

    def log(self, message, level="INFO"):
        """Log de mensagem"""
        if self.log_callback:
            self.log_callback(message, level)

    def update_progress(self, progress_type, value, message=""):
        """Atualiza progresso"""
        if self.progress_callback:
            self.progress_callback(progress_type, value, message)

    def progress_hook(self, d):
        """Hook de progresso do yt-dlp"""
        if d['status'] == 'downloading':
            try:
                # Calcular porcentagem
                if 'total_bytes' in d:
                    total = d['total_bytes']
                elif 'total_bytes_estimate' in d:
                    total = d['total_bytes_estimate']
                else:
                    total = None

                if total:
                    downloaded = d.get('downloaded_bytes', 0)
                    percent = (downloaded / total) * 100
                    self.update_progress(
                        "download",
                        percent,
                        f"Baixando: {percent:.1f}% - {self._format_bytes(downloaded)} / {self._format_bytes(total)}"
                    )
            except Exception as e:
                self.log(f"Erro ao calcular progresso: {e}", "WARNING")

        elif d['status'] == 'finished':
            self.update_progress("download", 100, "Download concluído")
            self.log(f"Download concluído: {d.get('filename', 'arquivo')}", "SUCCESS")

        elif d['status'] == 'error':
            self.log("Erro durante download", "ERROR")

    def postprocessor_hook(self, d):
        """Hook de pós-processamento (conversão)"""
        if d['status'] == 'started':
            self.update_progress("conversion", 0, "Iniciando conversão...")
            self.log("Iniciando conversão/processamento...", "INFO")

        elif d['status'] == 'processing':
            self.update_progress("conversion", 50, "Processando...")

        elif d['status'] == 'finished':
            self.update_progress("conversion", 100, "Conversão concluída")
            self.log("Conversão concluída com sucesso", "SUCCESS")

    @staticmethod
    def _format_bytes(bytes_value):
        """Formata bytes para leitura humana"""
        for unit in ['B', 'KB', 'MB', 'GB']:
            if bytes_value < 1024.0:
                return f"{bytes_value:.1f} {unit}"
            bytes_value /= 1024.0
        return f"{bytes_value:.1f} TB"

    def download(self, url, convert_to_mp3=False, download_playlist=False, stop_check=None):
        """
        Baixa vídeo ou playlist do YouTube

        Args:
            url: URL do vídeo ou playlist
            convert_to_mp3: Se True, converte para MP3
            download_playlist: Se True, baixa playlist completa
            stop_check: Função que retorna True se deve parar

        Returns:
            bool: True se sucesso, False caso contrário
        """
        try:
            # Configurar opções do yt-dlp
            ydl_opts = {
                'format': 'bestvideo[ext=mp4]+bestaudio[ext=m4a]/best[ext=mp4]/best',
                'outtmpl': str(self.output_dir / '%(title)s.%(ext)s'),
                'progress_hooks': [self.progress_hook],
                'postprocessor_hooks': [self.postprocessor_hook],
                'ffmpeg_location': self.ffmpeg_location,
                'quiet': False,
                'no_warnings': False,
                'extract_flat': False,
            }

            # Configurar playlist
            if download_playlist:
                ydl_opts['noplaylist'] = False
                self.log("Modo playlist ativado", "INFO")
            else:
                ydl_opts['noplaylist'] = True
                self.log("Baixando apenas vídeo único", "INFO")

            # Configurar conversão para MP3
            if convert_to_mp3:
                ydl_opts['format'] = 'bestaudio/best'
                ydl_opts['postprocessors'] = [{
                    'key': 'FFmpegExtractAudio',
                    'preferredcodec': 'mp3',
                    'preferredquality': '192',
                }]
                self.log("Modo MP3 ativado - será extraído apenas o áudio", "INFO")
            else:
                # Mesclar vídeo e áudio
                ydl_opts['postprocessors'] = [{
                    'key': 'FFmpegVideoConvertor',
                    'preferedformat': 'mp4',
                }]

            # Adicionar metadata
            ydl_opts['postprocessors'].append({
                'key': 'FFmpegMetadata',
                'add_metadata': True,
            })

            # Obter informações do vídeo primeiro
            self.log("Obtendo informações do vídeo...", "INFO")
            with yt_dlp.YoutubeDL({'quiet': True}) as ydl_info:
                try:
                    info = ydl_info.extract_info(url, download=False)

                    if 'entries' in info:
                        # É uma playlist
                        num_videos = len(info['entries'])
                        self.log(f"Playlist detectada com {num_videos} vídeos", "INFO")

                        if not download_playlist:
                            self.log("Baixando apenas o primeiro vídeo da playlist", "WARNING")
                    else:
                        # Vídeo único
                        title = info.get('title', 'Desconhecido')
                        duration = info.get('duration', 0)
                        self.log(f"Vídeo: {title}", "INFO")
                        self.log(f"Duração: {self._format_duration(duration)}", "INFO")

                except Exception as e:
                    self.log(f"Erro ao obter informações: {e}", "ERROR")
                    return False

            # Iniciar download
            self.log("Iniciando download...", "INFO")
            self.update_progress("download", 0, "Preparando...")

            with yt_dlp.YoutubeDL(ydl_opts) as ydl:
                try:
                    # Verificar se deve parar antes de começar
                    if stop_check and stop_check():
                        self.log("Download cancelado antes de iniciar", "WARNING")
                        return False

                    # Baixar
                    error_code = ydl.download([url])

                    # Verificar se houve erro
                    if error_code != 0:
                        self.log("Download retornou código de erro", "ERROR")
                        return False

                    # Verificar se foi cancelado
                    if stop_check and stop_check():
                        self.log("Download cancelado", "WARNING")
                        return False

                    return True

                except Exception as e:
                    self.log(f"Erro durante download: {str(e)}", "ERROR")
                    return False

        except Exception as e:
            self.log(f"Erro geral no download: {str(e)}", "ERROR")
            return False

    @staticmethod
    def _format_duration(seconds):
        """Formata duração em segundos para string legível"""
        if not seconds:
            return "Desconhecida"

        hours = seconds // 3600
        minutes = (seconds % 3600) // 60
        secs = seconds % 60

        if hours > 0:
            return f"{hours}h {minutes}m {secs}s"
        elif minutes > 0:
            return f"{minutes}m {secs}s"
        else:
            return f"{secs}s"

    def get_video_info(self, url):
        """
        Obtém informações sobre o vídeo sem baixar

        Args:
            url: URL do vídeo

        Returns:
            dict: Informações do vídeo ou None em caso de erro
        """
        try:
            with yt_dlp.YoutubeDL({'quiet': True}) as ydl:
                info = ydl.extract_info(url, download=False)
                return info
        except Exception as e:
            self.log(f"Erro ao obter informações: {e}", "ERROR")
            return None
