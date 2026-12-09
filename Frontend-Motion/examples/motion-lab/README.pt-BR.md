# Laboratório de implementação Frontend Motion

[English](README.md) · [Documentação da skill](../../README.pt-BR.md)

Exemplo real React + Motion usado na gravação do README. Implementa drawer não modal com mola, indicador de abas `layoutId` e feedback de botão/estado. Inclui abas por setas, Escape/restauração de foco, interrupção, mudança dinâmica de reduced motion e layout para telas estreitas.

## Executar

Requer Node 22.12+ e npm; o lockfile fixa dependências. Localmente foi usado Node 26.

```sh
cd Frontend-Motion/examples/motion-lab
npm ci
npx playwright install chromium
npm run dev
```

Abra o endereço local informado pelo Vite. O exemplo é independente; Node e suas dependências frontend não são necessários para instalar/usar a skill de texto.

## Verificar

```sh
npm run build
npm test
```

Playwright inicia Vite em `127.0.0.1:4173` e verifica quatro comportamentos: reversão/foco do drawer, abas/estado por teclado, reduced motion dinâmico e overflow mobile. Os testes não medem taxa de quadros nem constituem auditoria completa de acessibilidade. O drawer não é modal; inert/focus trap do fundo não fazem parte de seu contrato.

## Capturar

Em um terminal execute `npm run dev -- --port 4173 --strictPort`; em outro, `npm run capture`. São gravados vídeo WebM em tempo real e 128 capturas do Chromium, com atraso mínimo de 50 ms mais o custo da captura. Na raiz, instale ferramentas opcionais com `python -m pip install -r scripts/requirements-media.txt` e execute `python scripts/render_media.py` para codificar o GIF com intervalos observados. Capture depois dos testes, pois novas execuções do Playwright limpam `test-results/`.

Código: [src.jsx](src.jsx) · [Testes](tests/interactions.spec.js) · [Captura](capture.mjs) · [Origem](../../docs/demonstrations.pt-BR.md).

Código original sob [MIT](../../LICENSE). Dependências mantêm suas licenças; consulte `package-lock.json` e avisos dos pacotes.
