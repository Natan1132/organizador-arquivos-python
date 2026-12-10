from pathlib import Path
import shutil

pasta_alvo = Path.home() / "Downloads"

categorias = {
    "Imagens": [".jpg", ".jpeg", ".png", ".gif", ".webp"],
    "Documentos": [".pdf", ".docx", ".txt", ".xlsx", ".csv", ".pptx"],
    "Instaladores": [".exe", ".msi", ".zip", ".rar"],
    "Videos_e_Audios": [".mp4", ".mkv", ".mp3", ".wav"],
}

for arquivo in pasta_alvo.iterdir():
    if arquivo.is_dir():
        continue

    extensao = arquivo.suffix.lower()
    movido = False

    for nome_pasta, extensoes in categorias.items():
        if extensao in extensoes:
            destino = pasta_alvo / nome_pasta
            destino.mkdir(exist_ok=True)

            shutil.move(str(arquivo), str(destino / arquivo.name))
            print(f"Movido: {arquivo.name} -> {nome_pasta}/")
            movido = True
            break
    if not movido:
        print(f"Ignorado (sem categoria): {arquivo.name}")
print("\nOrganização concluída!")