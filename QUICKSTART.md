# Início Rápido - YouTube Downloader

## Para Usuários

### Instalação
1. Baixe `YouTubeDownloader-Setup-1.0.0.exe`
2. Execute o instalador
3. Clique em "Avançar" → "Instalar"
4. Pronto!

### Primeiro Uso

1. **Abra o aplicativo**
   - Procure "YouTube Downloader" no menu Iniciar
   - Ou clique no ícone da área de trabalho

2. **Baixar um vídeo**
   - Copie a URL do YouTube: `https://youtube.com/watch?v=...`
   - Cole no campo "URL do YouTube"
   - Clique em "Baixar"
   - Aguarde a conclusão

3. **Ver seus downloads**
   - Clique em "Abrir Pasta"
   - Seus vídeos estão lá!

### Recursos Comuns

#### Baixar Apenas Áudio (MP3)
1. Cole a URL
2. ✓ Marque "Converter para MP3"
3. Clique em "Baixar"

#### Baixar Playlist
1. Cole a URL da playlist
2. Quando perguntado, clique "Sim"
3. Aguarde todos os vídeos baixarem

#### Parar Download
- Clique em "Parar" a qualquer momento

#### Atualizar Ferramentas
- Se parar de funcionar, clique em "Atualizar yt-dlp"

## Para Desenvolvedores

### Setup Rápido

```bash
# Clone
git clone https://github.com/yourusername/ytdown.git
cd ytdown

# Instale dependências
pip install -r requirements.txt

# Execute
python src/main.py
```

### Build Rápido

```bash
# Compilar executável
python build.py

# Testar
dist/YouTubeDownloader/YouTubeDownloader.exe
```

### Estrutura

```
src/
├── main.py        # Interface gráfica (tkinter)
├── downloader.py  # Lógica de download (yt-dlp)
└── updater.py     # Atualizador de ferramentas
```

## Perguntas Frequentes

### P: Onde os vídeos são salvos?
**R:** Por padrão em `C:\Users\SeuNome\Downloads\YouTubeDownloader`

### P: Posso mudar a pasta?
**R:** Sim! Use o botão "Procurar..." nas opções

### P: Qual a melhor qualidade?
**R:** O programa sempre baixa a melhor disponível automaticamente

### P: Funciona com playlists?
**R:** Sim! O programa detecta automaticamente

### P: Funciona offline?
**R:** Não, precisa de internet para baixar vídeos

### P: É seguro?
**R:** Sim! Código aberto, pode verificar o fonte

### P: É legal?
**R:** Use apenas para seus vídeos ou com permissão do criador

### P: Parou de funcionar?
**R:** Clique em "Atualizar yt-dlp" - YouTube muda frequentemente

### P: Demora muito?
**R:** Depende do tamanho do vídeo e sua internet

### P: Posso baixar de outros sites?
**R:** Esta versão é focada no YouTube

## Atalhos de Teclado

- `Ctrl + V` - Cola URL no campo
- `Enter` - Inicia download (quando no campo URL)
- `Esc` - Fecha janelas de diálogo

## Próximos Passos

- Leia o [README completo](README.md)
- Veja [instruções de build](BUILD.md)
- Reporte bugs em Issues

---

**Divirta-se! 🎉**
