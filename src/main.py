"""
YouTube Downloader - Aplicação principal
Download de vídeos e playlists do YouTube com interface gráfica
"""

import tkinter as tk
from tkinter import ttk, scrolledtext, messagebox, filedialog
import os
import sys
import threading
import queue
from pathlib import Path
from downloader import YouTubeDownloader
from updater import ToolUpdater


class YouTubeDownloaderApp:
    def __init__(self, root):
        self.root = root
        self.root.title("YouTube Downloader")
        self.root.geometry("800x700")
        self.root.resizable(True, True)

        # Diretório de downloads padrão
        self.downloads_dir = Path.home() / "Downloads" / "YouTubeDownloader"
        self.downloads_dir.mkdir(parents=True, exist_ok=True)

        # Fila para comunicação entre threads
        self.log_queue = queue.Queue()

        # Controle de download
        self.is_downloading = False
        self.stop_requested = False

        # Inicializar downloader
        self.downloader = None

        # Configurar interface
        self.setup_ui()

        # Iniciar processamento de logs
        self.process_log_queue()

    def setup_ui(self):
        """Configura toda a interface gráfica"""

        # Frame principal
        main_frame = ttk.Frame(self.root, padding="10")
        main_frame.grid(row=0, column=0, sticky=(tk.W, tk.E, tk.N, tk.S))

        # Configurar grid
        self.root.columnconfigure(0, weight=1)
        self.root.rowconfigure(0, weight=1)
        main_frame.columnconfigure(1, weight=1)

        # === SEÇÃO DE URL ===
        ttk.Label(main_frame, text="URL do YouTube:", font=('Arial', 10, 'bold')).grid(
            row=0, column=0, sticky=tk.W, pady=(0, 5)
        )

        self.url_entry = ttk.Entry(main_frame, width=60)
        self.url_entry.grid(row=1, column=0, columnspan=2, sticky=(tk.W, tk.E), pady=(0, 10))

        # === OPÇÕES ===
        options_frame = ttk.LabelFrame(main_frame, text="Opções", padding="10")
        options_frame.grid(row=2, column=0, columnspan=2, sticky=(tk.W, tk.E), pady=(0, 10))
        options_frame.columnconfigure(0, weight=1)

        # Checkbox MP3
        self.mp3_var = tk.BooleanVar()
        ttk.Checkbutton(
            options_frame,
            text="Converter para MP3 (somente áudio)",
            variable=self.mp3_var
        ).grid(row=0, column=0, sticky=tk.W, pady=2)

        # Checkbox Playlist
        self.playlist_var = tk.BooleanVar()
        ttk.Checkbutton(
            options_frame,
            text="Baixar playlist completa (se aplicável)",
            variable=self.playlist_var
        ).grid(row=1, column=0, sticky=tk.W, pady=2)

        # Diretório de destino
        dest_frame = ttk.Frame(options_frame)
        dest_frame.grid(row=2, column=0, sticky=(tk.W, tk.E), pady=(5, 0))
        dest_frame.columnconfigure(1, weight=1)

        ttk.Label(dest_frame, text="Pasta de destino:").grid(row=0, column=0, sticky=tk.W)

        self.dest_entry = ttk.Entry(dest_frame, width=40)
        self.dest_entry.insert(0, str(self.downloads_dir))
        self.dest_entry.grid(row=0, column=1, sticky=(tk.W, tk.E), padx=(5, 5))

        ttk.Button(
            dest_frame,
            text="Procurar...",
            command=self.browse_destination
        ).grid(row=0, column=2)

        # === BOTÕES DE AÇÃO ===
        buttons_frame = ttk.Frame(main_frame)
        buttons_frame.grid(row=3, column=0, columnspan=2, pady=(0, 10))

        self.download_btn = ttk.Button(
            buttons_frame,
            text="Baixar",
            command=self.start_download,
            width=15
        )
        self.download_btn.grid(row=0, column=0, padx=5)

        self.stop_btn = ttk.Button(
            buttons_frame,
            text="Parar",
            command=self.stop_download,
            state=tk.DISABLED,
            width=15
        )
        self.stop_btn.grid(row=0, column=1, padx=5)

        ttk.Button(
            buttons_frame,
            text="Abrir Pasta",
            command=self.open_downloads_folder,
            width=15
        ).grid(row=0, column=2, padx=5)

        # === PROGRESSO DE DOWNLOAD ===
        progress_frame = ttk.LabelFrame(main_frame, text="Progresso", padding="10")
        progress_frame.grid(row=4, column=0, columnspan=2, sticky=(tk.W, tk.E), pady=(0, 10))
        progress_frame.columnconfigure(0, weight=1)

        ttk.Label(progress_frame, text="Download:").grid(row=0, column=0, sticky=tk.W)

        self.download_progress = ttk.Progressbar(
            progress_frame,
            mode='determinate',
            length=400
        )
        self.download_progress.grid(row=1, column=0, sticky=(tk.W, tk.E), pady=(2, 10))

        self.download_label = ttk.Label(progress_frame, text="Aguardando...")
        self.download_label.grid(row=2, column=0, sticky=tk.W)

        ttk.Label(progress_frame, text="Conversão:").grid(row=3, column=0, sticky=tk.W, pady=(10, 0))

        self.conversion_progress = ttk.Progressbar(
            progress_frame,
            mode='determinate',
            length=400
        )
        self.conversion_progress.grid(row=4, column=0, sticky=(tk.W, tk.E), pady=(2, 10))

        self.conversion_label = ttk.Label(progress_frame, text="Aguardando...")
        self.conversion_label.grid(row=5, column=0, sticky=tk.W)

        # === LOG ===
        log_frame = ttk.LabelFrame(main_frame, text="Log de Status", padding="10")
        log_frame.grid(row=5, column=0, columnspan=2, sticky=(tk.W, tk.E, tk.N, tk.S), pady=(0, 10))
        log_frame.columnconfigure(0, weight=1)
        log_frame.rowconfigure(0, weight=1)
        main_frame.rowconfigure(5, weight=1)

        self.log_text = scrolledtext.ScrolledText(
            log_frame,
            height=12,
            width=70,
            state=tk.DISABLED,
            wrap=tk.WORD
        )
        self.log_text.grid(row=0, column=0, sticky=(tk.W, tk.E, tk.N, tk.S))

        # === FERRAMENTAS ===
        tools_frame = ttk.Frame(main_frame)
        tools_frame.grid(row=6, column=0, columnspan=2)

        ttk.Button(
            tools_frame,
            text="Atualizar yt-dlp",
            command=self.update_ytdlp
        ).grid(row=0, column=0, padx=5)

        ttk.Button(
            tools_frame,
            text="Atualizar FFmpeg",
            command=self.update_ffmpeg
        ).grid(row=0, column=1, padx=5)

        ttk.Button(
            tools_frame,
            text="Sobre",
            command=self.show_about
        ).grid(row=0, column=2, padx=5)

    def log(self, message, level="INFO"):
        """Adiciona mensagem ao log"""
        self.log_queue.put((message, level))

    def process_log_queue(self):
        """Processa mensagens da fila de log"""
        try:
            while True:
                message, level = self.log_queue.get_nowait()

                self.log_text.config(state=tk.NORMAL)

                # Adicionar timestamp
                from datetime import datetime
                timestamp = datetime.now().strftime("%H:%M:%S")

                # Definir cor baseada no nível
                if level == "ERROR":
                    tag = "error"
                    self.log_text.tag_config("error", foreground="red")
                elif level == "SUCCESS":
                    tag = "success"
                    self.log_text.tag_config("success", foreground="green")
                elif level == "WARNING":
                    tag = "warning"
                    self.log_text.tag_config("warning", foreground="orange")
                else:
                    tag = "info"
                    self.log_text.tag_config("info", foreground="black")

                self.log_text.insert(tk.END, f"[{timestamp}] {message}\n", tag)
                self.log_text.see(tk.END)
                self.log_text.config(state=tk.DISABLED)

        except queue.Empty:
            pass

        # Agendar próxima verificação
        self.root.after(100, self.process_log_queue)

    def browse_destination(self):
        """Abre diálogo para selecionar pasta de destino"""
        folder = filedialog.askdirectory(initialdir=self.dest_entry.get())
        if folder:
            self.dest_entry.delete(0, tk.END)
            self.dest_entry.insert(0, folder)

    def open_downloads_folder(self):
        """Abre a pasta de downloads"""
        folder = self.dest_entry.get()
        if os.path.exists(folder):
            if sys.platform == 'win32':
                os.startfile(folder)
            else:
                import subprocess
                subprocess.Popen(['xdg-open', folder])
        else:
            messagebox.showwarning("Aviso", "A pasta de destino não existe.")

    def start_download(self):
        """Inicia o download"""
        url = self.url_entry.get().strip()

        if not url:
            messagebox.showwarning("Aviso", "Por favor, insira uma URL.")
            return

        if not url.startswith(('http://', 'https://')):
            messagebox.showwarning("Aviso", "URL inválida.")
            return

        # Verificar se é playlist
        if 'playlist' in url or 'list=' in url:
            if not self.playlist_var.get():
                response = messagebox.askyesno(
                    "Playlist Detectada",
                    "Esta URL parece ser uma playlist.\n\nDeseja baixar a playlist completa?"
                )
                self.playlist_var.set(response)

        # Atualizar UI
        self.is_downloading = True
        self.stop_requested = False
        self.download_btn.config(state=tk.DISABLED)
        self.stop_btn.config(state=tk.NORMAL)

        # Resetar progresso
        self.download_progress['value'] = 0
        self.conversion_progress['value'] = 0
        self.download_label.config(text="Iniciando...")
        self.conversion_label.config(text="Aguardando...")

        # Iniciar download em thread separada
        download_thread = threading.Thread(
            target=self.download_thread,
            args=(url, self.dest_entry.get(), self.mp3_var.get(), self.playlist_var.get()),
            daemon=True
        )
        download_thread.start()

    def download_thread(self, url, dest, mp3, playlist):
        """Thread de download"""
        try:
            self.log(f"Iniciando download: {url}", "INFO")

            # Criar downloader
            self.downloader = YouTubeDownloader(
                dest,
                self.progress_callback,
                self.log
            )

            # Baixar
            success = self.downloader.download(url, mp3, playlist, lambda: self.stop_requested)

            if success and not self.stop_requested:
                self.log("Download concluído com sucesso!", "SUCCESS")
                messagebox.showinfo("Sucesso", "Download concluído!")
            elif self.stop_requested:
                self.log("Download cancelado pelo usuário.", "WARNING")
            else:
                self.log("Download falhou. Verifique o log para detalhes.", "ERROR")

        except Exception as e:
            self.log(f"Erro durante download: {str(e)}", "ERROR")
            messagebox.showerror("Erro", f"Erro durante download:\n{str(e)}")

        finally:
            # Resetar UI
            self.is_downloading = False
            self.download_btn.config(state=tk.NORMAL)
            self.stop_btn.config(state=tk.DISABLED)
            self.download_label.config(text="Concluído" if not self.stop_requested else "Cancelado")
            self.conversion_label.config(text="Concluído" if not self.stop_requested else "Cancelado")

    def progress_callback(self, progress_type, value, message=""):
        """Callback de progresso"""
        if progress_type == "download":
            self.download_progress['value'] = value
            if message:
                self.download_label.config(text=message)
        elif progress_type == "conversion":
            self.conversion_progress['value'] = value
            if message:
                self.conversion_label.config(text=message)

    def stop_download(self):
        """Para o download atual"""
        if self.is_downloading:
            response = messagebox.askyesno(
                "Confirmar",
                "Deseja realmente parar o download?"
            )
            if response:
                self.stop_requested = True
                self.log("Parando download...", "WARNING")

    def update_ytdlp(self):
        """Atualiza yt-dlp"""
        self.log("Iniciando atualização do yt-dlp...", "INFO")

        def update_thread():
            updater = ToolUpdater(self.log)
            success = updater.update_ytdlp()
            if success:
                messagebox.showinfo("Sucesso", "yt-dlp atualizado com sucesso!")
            else:
                messagebox.showerror("Erro", "Falha ao atualizar yt-dlp. Verifique o log.")

        threading.Thread(target=update_thread, daemon=True).start()

    def update_ffmpeg(self):
        """Atualiza FFmpeg"""
        self.log("Iniciando atualização do FFmpeg...", "INFO")

        def update_thread():
            updater = ToolUpdater(self.log)
            success = updater.update_ffmpeg()
            if success:
                messagebox.showinfo("Sucesso", "FFmpeg atualizado com sucesso!")
            else:
                messagebox.showerror("Erro", "Falha ao atualizar FFmpeg. Verifique o log.")

        threading.Thread(target=update_thread, daemon=True).start()

    def show_about(self):
        """Mostra informações sobre o aplicativo"""
        about_text = """YouTube Downloader v1.0

Download de vídeos e playlists do YouTube
com suporte a conversão para MP3.

Desenvolvido com:
- Python
- yt-dlp
- FFmpeg

© 2024 - Todos os direitos reservados"""

        messagebox.showinfo("Sobre", about_text)


def main():
    """Função principal"""
    root = tk.Tk()
    app = YouTubeDownloaderApp(root)
    root.mainloop()


if __name__ == "__main__":
    main()
