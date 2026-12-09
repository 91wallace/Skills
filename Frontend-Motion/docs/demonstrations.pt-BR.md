# Origem da demonstração

[English](demonstrations.md) · [Skill](../README.pt-BR.md)

O GIF do README é gerado a partir da [implementação React versionada](../examples/motion-lab/src.jsx), renderizada no Chromium por Playwright. Não utiliza animação externa de catálogo nem imagem de interface simulada. O poster é captura do mesmo código; os banners são gráficos SVG originais e estáticos, não evidência de animação.

Configuração: viewport 960×600, 128 capturas com intervalo mínimo de 50 ms mais o custo da captura e GIF 840×525 usando os intervalos realmente observados. O navegador roda em tempo real para compartilhar a linha de renderização entre Web Animations nativas e Motion. Uma [gravação WebM](../assets/motion-demo.webm) separada preserva o vídeo do navegador. A sequência de ações é reproduzível, mas não mede taxa de quadros. As ações selecionam uma aba, abrem/fecham o drawer, mudam a aba e acionam/restauram o feedback. O aplicativo respeita reduced motion no uso real; reprodução do GIF no GitHub não possui o controle da aplicação, portanto há [alternativa estática](../assets/demo-poster.png).

Reproduza com as [instruções do laboratório](../examples/motion-lab/README.pt-BR.md), [capture.mjs](../examples/motion-lab/capture.mjs) e [render_media.py](../../scripts/render_media.py). Saídas temporárias em `test-results/` são ignoradas; a mídia final fica versionada em `assets/`.

Os [metadados da captura](../assets/capture.json) registram SHA-256 do código e intervalos observados. O codificador GIF pode juntar frames consecutivos idênticos; o número de capturas não precisa ser igual ao de frames codificados. O WebM preserva o tempo real do vídeo, independente da amostragem do GIF.

Quatro testes Chromium cobrem interrupção/foco do drawer, semântica de abas/estado, mudança dinâmica de reduced motion e overflow em 390 px. Passaram localmente após assinatura explícita de `matchMedia`: o hook Motion instalado inicializa a preferência, mas não provoca rerender por mudanças posteriores. É uma decisão concreta de integração sustentada por teste que falhou e passou após correção. As capturas são revisadas visualmente em desktop e mobile. Essa evidência não certifica todos os padrões de animação nem agentes indisponíveis.
