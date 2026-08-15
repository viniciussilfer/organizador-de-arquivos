import shutil
from pathlib import Path

caminho = Path('.')

destinos = {
    '.docx': 'avulsos/documentos',
    '.xlsx': 'avulsos/planilhas',
    '.pdf': 'avulsos/PDF',
    '.zip': 'avulsos/ZIP',
    '.7z': 'avulsos/ZIP',
    '.rar': 'avulsos/ZIP',
    '.apk': 'APK',
    '.png': 'avulsos/imagens',
    '.jpg': 'avulsos/imagens',
    '.jfif': 'avulsos/imagens',
}

for arquivo in caminho.iterdir():
    destino = destinos.get(arquivo.suffix.lower())
    if destino:
        pasta = caminho / destino
        pasta.mkdir(parents=True, exist_ok=True)
        shutil.move(arquivo, pasta)
