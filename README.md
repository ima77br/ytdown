# YouTube Downloader

Software profissional para Windows que permite baixar vídeos e playlists do YouTube com interface gráfica intuitiva.

## Características

- **Interface Gráfica Moderna**: Interface amigável e fácil de usar
- **Download de Vídeos**: Baixe vídeos do YouTube na melhor qualidade disponível
- **Download de Playlists**: Suporte completo para download de playlists inteiras
- **Conversão para MP3**: Extraia apenas o áudio dos vídeos em formato MP3
- **Barra de Progresso**: Acompanhe o progresso do download e conversão em tempo real
- **Painel de Log**: Visualize todos os eventos, erros e progressos
- **Botão de Parar**: Cancele downloads a qualquer momento
- **Nomes Automáticos**: Arquivos salvos com o título original do vídeo
- **Atualização de Ferramentas**: Atualize yt-dlp e FFmpeg diretamente pelo aplicativo
- **Abrir Pasta**: Acesso rápido à pasta de downloads

## Requisitos

### Para Usar (Instalador)
- Windows 7 ou superior
- Conexão com internet

### Para Desenvolvimento
- Python 3.8 ou superior
- pip (gerenciador de pacotes Python)
- Inno Setup (para criar instalador)

## Instalação

### Método 1: Usando o Instalador (Recomendado)

1. Baixe o arquivo `YouTubeDownloader-Setup-1.0.0.exe`
2. Execute o instalador
3. Siga as instruções na tela
4. Pronto! O aplicativo está instalado

### Método 2: Executando do Código Fonte

1. Clone o repositório:
```bash
git clone https://github.com/yourusername/ytdown.git
cd ytdown
```

2. Instale as dependências:
```bash
pip install -r requirements.txt
```

3. Execute o aplicativo:
```bash
python src/main.py
```

## Como Usar

1. **Cole a URL**: Copie o link do vídeo ou playlist do YouTube e cole no campo de URL
2. **Escolha as Opções**:
   - Marque "Converter para MP3" se deseja apenas o áudio
   - Marque "Baixar playlist completa" se a URL for uma playlist
   - Escolha a pasta de destino (opcional)
3. **Clique em Baixar**: O download começará automaticamente
4. **Acompanhe o Progresso**: Veja o progresso em tempo real nas barras e no log
5. **Pronto**: Quando concluído, clique em "Abrir Pasta" para ver seus arquivos

## Recursos Detalhados

### Download de Vídeos
- Detecta automaticamente a melhor qualidade disponível
- Suporta vídeos em 4K, Full HD, HD, etc.
- Combina vídeo e áudio para melhor qualidade

### Download de Playlists
- Detecta automaticamente se a URL é uma playlist
- Pergunta se deseja baixar toda a playlist ou apenas um vídeo
- Mostra progresso individual de cada vídeo

### Conversão para MP3
- Extrai áudio em alta qualidade (192 kbps)
- Mantém metadados do vídeo
- Processo automático após o download

### Painel de Status
- Log detalhado de todas as operações
- Códigos de cor:
  - **Preto**: Informações gerais
  - **Verde**: Sucesso
  - **Laranja**: Avisos
  - **Vermelho**: Erros

### Atualização de Ferramentas

#### yt-dlp
- Clique em "Atualizar yt-dlp" no painel de ferramentas
- Aguarde a conclusão da atualização
- Útil quando o YouTube faz mudanças em sua plataforma

#### FFmpeg
- Clique em "Atualizar FFmpeg" no painel de ferramentas
- Baixa a versão mais recente do FFmpeg
- Necessário para conversões de vídeo/áudio

## Estrutura do Projeto

```
ytdown/
├── src/
│   ├── main.py          # Aplicação principal com interface gráfica
│   ├── downloader.py    # Lógica de download usando yt-dlp
│   └── updater.py       # Sistema de atualização de ferramentas
├── installer/
│   └── setup.iss        # Script do Inno Setup
├── resources/
│   └── (ícones e recursos)
├── downloads/           # Pasta padrão de downloads
├── ffmpeg/             # FFmpeg bundled
├── requirements.txt    # Dependências Python
├── build.py           # Script de build
└── README.md          # Este arquivo
```

## Build do Projeto

### 1. Preparar Ambiente

```bash
# Instalar dependências
pip install -r requirements.txt
```

### 2. Criar Executável

```bash
# Executar script de build
python build.py
```

Isso irá:
- Baixar FFmpeg automaticamente
- Criar arquivo .spec para PyInstaller
- Compilar aplicação em um executável
- Gerar pasta `dist/YouTubeDownloader/`

### 3. Criar Instalador

Requisitos:
- Inno Setup instalado ([Download](https://jrsoftware.org/isdl.php))

Passos:
1. Abra `installer/setup.iss` no Inno Setup
2. Clique em "Build" > "Compile"
3. O instalador será criado em `output/YouTubeDownloader-Setup-1.0.0.exe`

## Dependências

### Python
- `yt-dlp`: Download de vídeos do YouTube
- `requests`: Requisições HTTP para atualizações
- `pillow`: Processamento de imagens (se necessário)
- `pyinstaller`: Empacotamento do executável

### Ferramentas Externas
- **FFmpeg**: Conversão e processamento de vídeo/áudio
- **yt-dlp**: Engine de download do YouTube

## Solução de Problemas

### Erro ao Baixar Vídeo
1. Verifique se a URL está correta
2. Verifique sua conexão com internet
3. Tente atualizar o yt-dlp clicando em "Atualizar yt-dlp"
4. Se o erro persistir, verifique o log para mais detalhes

### Erro ao Converter para MP3
1. Verifique se o FFmpeg está instalado corretamente
2. Tente atualizar o FFmpeg clicando em "Atualizar FFmpeg"
3. Verifique se há espaço em disco suficiente

### Download Lento
- Depende da sua velocidade de internet
- Vídeos em alta qualidade são maiores e levam mais tempo

### O YouTube Mudou e Não Funciona Mais
1. Clique em "Atualizar yt-dlp"
2. Aguarde a atualização completar
3. Tente novamente

## Avisos Legais

- Este software é apenas para uso educacional e pessoal
- Respeite os direitos autorais dos criadores de conteúdo
- Não use para pirataria ou distribuição não autorizada
- Use apenas para fazer backup de seus próprios vídeos ou com permissão do criador

## Licença

Este projeto é fornecido "como está", sem garantias de qualquer tipo.

## Contribuindo

Contribuições são bem-vindas! Sinta-se à vontade para:
- Reportar bugs
- Sugerir novos recursos
- Enviar pull requests

## Suporte

Para problemas ou dúvidas:
1. Verifique a seção "Solução de Problemas" acima
2. Verifique as issues no GitHub
3. Abra uma nova issue descrevendo seu problema

## Changelog

### v1.0.0 (2024-12-26)
- Lançamento inicial
- Download de vídeos e playlists
- Conversão para MP3
- Interface gráfica completa
- Sistema de atualização de ferramentas
- Painel de log e status
- Barras de progresso
- Instalador para Windows

## Créditos

- **yt-dlp**: [https://github.com/yt-dlp/yt-dlp](https://github.com/yt-dlp/yt-dlp)
- **FFmpeg**: [https://ffmpeg.org/](https://ffmpeg.org/)
- **Python**: [https://www.python.org/](https://www.python.org/)
- **PyInstaller**: [https://www.pyinstaller.org/](https://www.pyinstaller.org/)
- **Inno Setup**: [https://jrsoftware.org/isinfo.php](https://jrsoftware.org/isinfo.php)

---

**Desenvolvido com ❤️ usando Python**
