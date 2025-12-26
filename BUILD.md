# Guia de Build - YouTube Downloader

Este documento contém instruções detalhadas para compilar e empacotar o YouTube Downloader.

## Pré-requisitos

### Software Necessário

1. **Python 3.8+**
   - Download: https://www.python.org/downloads/
   - Durante instalação, marque "Add Python to PATH"

2. **Git** (opcional, para clonar repositório)
   - Download: https://git-scm.com/downloads

3. **Inno Setup** (para criar instalador)
   - Download: https://jrsoftware.org/isdl.php
   - Instalar versão Unicode

### Dependências Python

Todas as dependências estão listadas em `requirements.txt`:
- yt-dlp
- requests
- pillow
- pyinstaller

## Passo a Passo

### 1. Clonar/Baixar o Projeto

```bash
git clone https://github.com/yourusername/ytdown.git
cd ytdown
```

Ou baixe e extraia o ZIP do repositório.

### 2. Criar Ambiente Virtual (Recomendado)

```bash
# Criar ambiente virtual
python -m venv venv

# Ativar ambiente virtual
# Windows:
venv\Scripts\activate
# Linux/Mac:
source venv/bin/activate
```

### 3. Instalar Dependências

```bash
pip install -r requirements.txt
```

### 4. Testar Aplicação

Antes de compilar, teste se funciona:

```bash
python src/main.py
```

A interface gráfica deve abrir. Teste as funcionalidades básicas.

### 5. Compilar Executável

Execute o script de build:

```bash
python build.py
```

Este script irá:
1. ✓ Verificar FFmpeg (baixa se necessário)
2. ✓ Criar arquivo .spec para PyInstaller
3. ✓ Limpar builds anteriores
4. ✓ Compilar com PyInstaller
5. ✓ Criar pasta `dist/YouTubeDownloader/`

**Duração**: 5-10 minutos (dependendo do seu PC)

### 6. Testar Executável

```bash
cd dist/YouTubeDownloader
YouTubeDownloader.exe
```

Teste todas as funcionalidades:
- [ ] Download de vídeo único
- [ ] Download de playlist
- [ ] Conversão para MP3
- [ ] Barra de progresso
- [ ] Botão de parar
- [ ] Abrir pasta
- [ ] Atualizar yt-dlp
- [ ] Atualizar FFmpeg

### 7. Criar Instalador

1. Abra o Inno Setup Compiler

2. Abra o arquivo: `installer/setup.iss`

3. Clique em **Build** → **Compile**

4. O instalador será criado em: `output/YouTubeDownloader-Setup-1.0.0.exe`

**Duração**: 2-3 minutos

### 8. Testar Instalador

1. Execute o instalador em uma máquina limpa (ou VM)
2. Siga o processo de instalação
3. Execute o aplicativo instalado
4. Teste todas as funcionalidades

## Estrutura de Arquivos Gerados

```
ytdown/
├── dist/
│   └── YouTubeDownloader/
│       ├── YouTubeDownloader.exe    # Executável principal
│       ├── ffmpeg/                  # FFmpeg bundled
│       ├── _internal/               # Dependências Python
│       └── ...
├── build/                          # Arquivos temporários (pode deletar)
├── output/
│   └── YouTubeDownloader-Setup-1.0.0.exe  # Instalador final
└── ...
```

## Solução de Problemas

### Erro: "No module named yt_dlp"

```bash
pip install yt-dlp
```

### Erro: "PyInstaller not found"

```bash
pip install pyinstaller
```

### Erro ao Baixar FFmpeg

1. Baixe manualmente de: https://www.gyan.dev/ffmpeg/builds/
2. Extraia para a pasta `ffmpeg/` na raiz do projeto
3. Execute `build.py` novamente

### Executável Não Inicia

1. Verifique antivírus (pode estar bloqueando)
2. Execute como administrador
3. Verifique logs em `%TEMP%`
4. Recompile com console ativado para debug:
   - Edite `build.py` e mude `--windowed` para `--console`

### Instalador Não Compila

1. Verifique se o Inno Setup está instalado corretamente
2. Verifique se o executável foi gerado em `dist/YouTubeDownloader/`
3. Verifique caminhos no arquivo `setup.iss`

## Build para Distribuição

### Checklist Pré-Release

- [ ] Todos os testes passando
- [ ] Versão atualizada em `setup.iss`
- [ ] README atualizado
- [ ] CHANGELOG atualizado
- [ ] Executável testado em Windows limpo
- [ ] Instalador testado
- [ ] Antivírus testado (VirusTotal)

### Reduzir Tamanho do Executável

1. **Usar UPX** (já ativado):
   - Download: https://upx.github.io/
   - Coloque `upx.exe` no PATH
   - PyInstaller usará automaticamente

2. **Excluir Módulos Desnecessários**:
   - Edite `YouTubeDownloader.spec`
   - Adicione módulos em `excludes=[]`

3. **Comprimir Instalador**:
   - No `setup.iss`, use `Compression=lzma2/max`

## Automatização (Avançado)

### Script Batch para Build Completo

Crie `build_all.bat`:

```batch
@echo off
echo === YouTube Downloader - Build Completo ===
echo.

echo [1/3] Instalando dependencias...
pip install -r requirements.txt

echo.
echo [2/3] Compilando executavel...
python build.py

echo.
echo [3/3] Criando instalador...
"C:\Program Files (x86)\Inno Setup 6\ISCC.exe" installer\setup.iss

echo.
echo === Build Concluido! ===
echo Instalador em: output\YouTubeDownloader-Setup-1.0.0.exe
pause
```

Execute `build_all.bat` para build completo automatizado.

## Dicas de Performance

### Durante Build

- Feche programas desnecessários
- Desative antivírus temporariamente (pode deixar lento)
- Use SSD se possível

### Otimizações

1. **Lazy Imports**: Importe módulos apenas quando necessário
2. **Reduzir Dependências**: Remova bibliotecas não utilizadas
3. **Code Splitting**: Separe código em módulos menores

## Publicação

### GitHub Releases

1. Crie tag de versão:
```bash
git tag -a v1.0.0 -m "Release v1.0.0"
git push origin v1.0.0
```

2. Vá em GitHub → Releases → New Release

3. Faça upload do instalador

4. Escreva notas de release

### Distribuição

- **GitHub**: Mais comum para open source
- **Website Próprio**: Melhor controle
- **Microsoft Store**: Requer certificado

## Atualizações Futuras

### Versionamento

Siga [Semantic Versioning](https://semver.org/):
- **MAJOR**: Mudanças incompatíveis
- **MINOR**: Novos recursos compatíveis
- **PATCH**: Correções de bugs

### Atualizar Versão

1. Edite `installer/setup.iss`:
   ```
   #define MyAppVersion "1.1.0"
   ```

2. Edite `src/main.py`:
   ```python
   about_text = """YouTube Downloader v1.1.0
   ```

3. Atualize `CHANGELOG.md`

4. Rebuild e redistribua

## Recursos Adicionais

- [PyInstaller Manual](https://pyinstaller.org/en/stable/)
- [Inno Setup Documentation](https://jrsoftware.org/ishelp/)
- [yt-dlp Documentation](https://github.com/yt-dlp/yt-dlp)
- [FFmpeg Documentation](https://ffmpeg.org/documentation.html)

## Suporte

Problemas durante build?
1. Verifique esta documentação
2. Procure em Issues do GitHub
3. Abra nova Issue com:
   - Sistema operacional
   - Versão Python
   - Erro completo
   - Passos para reproduzir

---

**Boa sorte com seu build! 🚀**
