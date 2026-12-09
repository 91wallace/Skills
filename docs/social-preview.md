# Social preview / Imagem de compartilhamento

Original assets: [collection banner](assets/banner.svg), [collection social PNG](assets/social-preview.png), [Frontend Motion banner](../Frontend-Motion/assets/banner.svg) and [skill social PNG](../Frontend-Motion/assets/social-preview.png).

The social PNG files are 1280×640, with opaque backgrounds and size below 1 MB. Regenerate vectors with `python scripts/brand.py`; install `scripts/requirements-media.txt` and Chromium (`python -m playwright install chromium`), then run `python scripts/render_media.py` to render PNG files. All lettering uses local system fonts; no external artwork or fonts are redistributed.

GitHub's documented social-preview setting requires a web UI upload; the supported repository REST/GraphQL update fields do not expose an image upload parameter. Committing a PNG or adding a README image does **not** configure repository Open Graph metadata. If no authenticated browser is available, this step must remain explicitly pending:

1. Open the repository's **Settings → General → Social preview → Edit → Upload an image**.
2. Upload `docs/assets/social-preview.png` from this checkout.
3. Save and verify the repository page's `og:image` points to the custom image.

[Official GitHub instructions](https://docs.github.com/en/repositories/managing-your-repositorys-settings-and-features/customizing-your-repository/customizing-your-repositorys-social-media-preview).

**Português:** os PNGs têm 1280×640, fundo opaco e menos de 1 MB. A imagem do README não configura o Open Graph do repositório. O campo não existe nas atualizações oficiais REST/GraphQL consultadas; sem navegador autenticado, o upload precisa ficar explicitamente pendente. Em **Settings → General → Social preview → Edit → Upload an image**, selecione `docs/assets/social-preview.png`, salve e confira `og:image`. Os comandos acima reproduzem os assets originais sem redistribuir fontes ou ilustrações externas.
