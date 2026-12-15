#!/usr/bin/env python3
"""Atualiza a playlist de canais esportivos a partir da fonte pública upstream."""

from pathlib import Path
from urllib.request import Request, urlopen

SOURCE = "https://iptv-org.github.io/iptv/categories/sports.m3u"
DESTINATION = Path(__file__).resolve().parents[1] / "canais-esportivos.m3u"


def main() -> None:
    request = Request(
        SOURCE,
        headers={"User-Agent": "futebol-global-playlist-updater/1.0"},
    )
    with urlopen(request, timeout=45) as response:
        text = response.read().decode("utf-8-sig")

    lines = [line.rstrip("\r") for line in text.splitlines() if line.strip()]
    if not lines or not lines[0].startswith("#EXTM3U"):
        raise SystemExit("A resposta da fonte não parece ser uma playlist M3U válida.")

    entries = sum(1 for line in lines if line.startswith("#EXTINF:"))
    if entries == 0:
        raise SystemExit("A playlist recebida não contém canais; arquivo antigo preservado.")

    # Mantém a playlist e adiciona uma nota de procedência para quem baixar o arquivo.
    output = [lines[0], f"# Fonte: {SOURCE}", *lines[1:]]
    content = "\r\n".join(output) + "\r\n"

    DESTINATION.parent.mkdir(parents=True, exist_ok=True)
    temporary = DESTINATION.with_suffix(".m3u.tmp")
    temporary.write_text(content, encoding="utf-8", newline="")
    temporary.replace(DESTINATION)
    print(f"Playlist atualizada: {entries} entradas -> {DESTINATION}")


if __name__ == "__main__":
    main()
