# SER POLÍTICA — site e painel de escrita

- `GUIA-DE-USO.md`: para quem escreve.
- `INSTALACAO.md`: para quem instala (uma vez).
- `content/ensaios/`: um arquivo por ensaio.
- `content/edicoes/`: textos de abertura das 4 edições.
- `uploads/`: fotos enviadas pelo painel.
- `gerador/`: gera o site (`python gerador/gerar.py`, precisa de Python 3.10+ e `pip install pyyaml`). O resultado fica em `public/`.
- `.pages.yml`: configura o painel de escrita.
- `.github/workflows/publicar.yml`: publica o site automaticamente.
