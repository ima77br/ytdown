"""
Script de build para o YouTube Downloader
Cria executável empacotado com PyInstaller
"""

import os
import sys
import shutil
import subprocess
from pathlib import Path


def download_ffmpeg():
    """Baixa FFmpeg se não existir"""
    print("Verificando FFmpeg...")

    ffmpeg_dir = Path(__file__).parent / "ffmpeg"

    if ffmpeg_dir.exists():
        print("FFmpeg já existe. Pulando download.")
        return True

    print("Baixando FFmpeg...")

    try:
        import requests
        import zipfile

        # URL do FFmpeg para Windows
        ffmpeg_url = "https://www.gyan.dev/ffmpeg/builds/ffmpeg-release-essentials.zip"

        # Criar diretório temporário
        temp_dir = Path(__file__).parent / "temp_ffmpeg"
        temp_dir.mkdir(exist_ok=True)

        # Baixar
        print("Baixando FFmpeg...")
        zip_path = temp_dir / "ffmpeg.zip"

        response = requests.get(ffmpeg_url, stream=True, timeout=60)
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
                        print(f"\rProgresso: {percent:.1f}%", end='')

        print("\nExtraindo FFmpeg...")

        with zipfile.ZipFile(zip_path, 'r') as zip_ref:
            zip_ref.extractall(temp_dir)

        # Encontrar pasta extraída
        extracted_dirs = [d for d in temp_dir.iterdir() if d.is_dir()]
        if not extracted_dirs:
            print("Erro: pasta extraída não encontrada")
            return False

        extracted_dir = extracted_dirs[0]

        # Mover
        shutil.move(str(extracted_dir), str(ffmpeg_dir))

        # Limpar
        shutil.rmtree(temp_dir, ignore_errors=True)

        print("FFmpeg baixado com sucesso!")
        return True

    except Exception as e:
        print(f"Erro ao baixar FFmpeg: {e}")
        return False


def build_exe():
    """Compila aplicação com PyInstaller"""
    print("\n" + "="*60)
    print("Compilando aplicação com PyInstaller...")
    print("="*60 + "\n")

    # Limpar builds anteriores
    dist_dir = Path(__file__).parent / "dist"
    build_dir = Path(__file__).parent / "build"

    if dist_dir.exists():
        print("Removendo build anterior...")
        shutil.rmtree(dist_dir, ignore_errors=True)

    if build_dir.exists():
        shutil.rmtree(build_dir, ignore_errors=True)

    # Executar PyInstaller
    spec_file = Path(__file__).parent / "YouTubeDownloader.spec"

    if spec_file.exists():
        # Usar arquivo .spec
        cmd = ["pyinstaller", "--clean", str(spec_file)]
    else:
        # Criar comando PyInstaller
        cmd = [
            "pyinstaller",
            "--name=YouTubeDownloader",
            "--onedir",
            "--windowed",
            "--clean",
            f"--add-data=ffmpeg{os.pathsep}ffmpeg",
            "--hidden-import=yt_dlp",
            "--hidden-import=requests",
            "--collect-all=yt_dlp",
            "src/main.py"
        ]

    print(f"Executando: {' '.join(cmd)}")

    result = subprocess.run(cmd, cwd=Path(__file__).parent)

    if result.returncode == 0:
        print("\n" + "="*60)
        print("Build concluído com sucesso!")
        print(f"Executável em: {dist_dir / 'YouTubeDownloader'}")
        print("="*60)
        return True
    else:
        print("\nErro durante build!")
        return False


def create_spec_file():
    """Cria arquivo .spec para PyInstaller"""
    print("Criando arquivo .spec...")

    spec_content = """# -*- mode: python ; coding: utf-8 -*-

block_cipher = None

a = Analysis(
    ['src/main.py'],
    pathex=[],
    binaries=[],
    datas=[('ffmpeg', 'ffmpeg')],
    hiddenimports=['yt_dlp', 'requests'],
    hookspath=[],
    hooksconfig={},
    runtime_hooks=[],
    excludes=[],
    win_no_prefer_redirects=False,
    win_private_assemblies=False,
    cipher=block_cipher,
    noarchive=False,
)

pyz = PYZ(a.pure, a.zipped_data, cipher=block_cipher)

exe = EXE(
    pyz,
    a.scripts,
    [],
    exclude_binaries=True,
    name='YouTubeDownloader',
    debug=False,
    bootloader_ignore_signals=False,
    strip=False,
    upx=True,
    console=False,
    disable_windowed_traceback=False,
    argv_emulation=False,
    target_arch=None,
    codesign_identity=None,
    entitlements_file=None,
)

coll = COLLECT(
    exe,
    a.binaries,
    a.zipfiles,
    a.datas,
    strip=False,
    upx=True,
    upx_exclude=[],
    name='YouTubeDownloader',
)
"""

    spec_path = Path(__file__).parent / "YouTubeDownloader.spec"
    with open(spec_path, 'w', encoding='utf-8') as f:
        f.write(spec_content)

    print(f"Arquivo .spec criado: {spec_path}")


def main():
    """Função principal"""
    print("\n" + "="*60)
    print("YouTube Downloader - Script de Build")
    print("="*60 + "\n")

    # Verificar se está no Windows
    if sys.platform != 'win32':
        print("Aviso: Este build foi projetado para Windows")
        response = input("Continuar mesmo assim? (s/n): ")
        if response.lower() != 's':
            return

    # Baixar FFmpeg
    if not download_ffmpeg():
        print("Erro ao baixar FFmpeg. Continuando sem FFmpeg...")

    # Criar arquivo .spec
    create_spec_file()

    # Build
    success = build_exe()

    if success:
        print("\n✓ Build finalizado!")
        print("\nPróximos passos:")
        print("1. Teste o executável em dist/YouTubeDownloader/YouTubeDownloader.exe")
        print("2. Execute o script do Inno Setup para criar o instalador")
    else:
        print("\n✗ Build falhou!")
        sys.exit(1)


if __name__ == "__main__":
    main()
