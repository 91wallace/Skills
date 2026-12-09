![Frontend Motion — engenharia de animação React e Next.js acessível para agentes de IA](assets/banner.svg)

# Frontend Motion — Animação frontend para agentes de IA

Crie, implemente, refatore e otimize animações em interfaces existentes. Agent Skill focada em React Animation, Next.js Animation e microinterações adequadas à stack, distribuída pelo [monorepo Skills](../README.pt-BR.md).

[![Licença](https://img.shields.io/github/license/91wallace/Skills?cacheSeconds=60)](LICENSE)
[![Versão da skill](https://img.shields.io/github/v/tag/91wallace/Skills?filter=frontend-motion%2Fv*&label=frontend-motion)](https://github.com/91wallace/Skills/releases)
[![CI](https://github.com/91wallace/Skills/actions/workflows/validate.yml/badge.svg)](https://github.com/91wallace/Skills/actions/workflows/validate.yml)
[![Compatibilidade dos instaladores](https://img.shields.io/github/actions/workflow/status/91wallace/Skills/validate.yml?label=cross-platform%20installers)](../docs/validation.md)

[Instalação](#instalação) · [Demonstração](#veja-a-implementação) · [Fluxo](#como-a-skill-funciona) · [Compatibilidade](#compatibilidade-com-agentes) · [Exemplos](#exemplos-de-uso) · [English](README.md)

## O problema

Um snippet pode parecer correto isoladamente e ainda quebrar foco, alterar o layout de um componente, adicionar dependências desnecessárias ou deixar estado incorreto quando interrompido. Frontend Motion orienta um fluxo delimitado: inspecionar o componente existente, reutilizar convenções, selecionar um padrão adequado, implementar e verificar o comportamento real.

O resultado é uma alteração de código no componente solicitado. Identidade visual, cores, layout, APIs públicas e regras de negócio permanecem no escopo definido. A skill não transforma uma animação em redesign nem aciona automaticamente outras skills.

## Veja a implementação

![Demo Motion React capturada no navegador: abas layoutId, drawer reversível com mola e feedback acessível de estado](assets/motion-demo.gif)

Esta gravação vem de [código React real](examples/motion-lab/src.jsx), não de um mockup. O laboratório utiliza `motion/react`, mola inicial `{ type: "spring", stiffness: 300, damping: 24 }`, `AnimatePresence`, indicador compartilhado de abas e controles operáveis por teclado. O tratamento de reduced motion acompanha mudanças da preferência com a página aberta.

[Alternativa estática](assets/demo-poster.png) · [Executar laboratório](examples/motion-lab/README.pt-BR.md) · [Origem da captura](docs/demonstrations.pt-BR.md) · [Testes de navegador](examples/motion-lab/tests/interactions.spec.js)

O drawer é intencionalmente não modal: não demonstra focus trap nem pretende substituir uma primitiva completa de diálogo de produção. Os testes cobrem a semântica realmente implementada. A gravação não é benchmark, certificação de auditoria ou garantia de resultado em todos os agentes.

## Instalação

A partir da raiz do monorepo, com Git, Python 3.10+ e PyYAML:

```sh
git clone https://github.com/91wallace/Skills.git
cd Skills
```

Windows PowerShell:

```powershell
py -3 -m pip install -r scripts/requirements-dev.txt
./scripts/install.ps1 install --skill frontend-motion --agent all
```

Linux / macOS:

```sh
python3 -m pip install -r scripts/requirements-dev.txt
bash scripts/install.sh install --skill frontend-motion --agent all
```

Escolha agente com `--agent codex`, `claude`, `antigravity`, `opencode` ou `hermes`. Use `--project /caminho/do/repositorio` para escopo de projeto, ou `--copy` para cópia gerenciada em vez de link. Node serve apenas ao laboratório opcional. [Guia de instalação, atualização, remoção e migração](../docs/installation.pt-BR.md).

## Compatibilidade com agentes

Frontend Motion pode ser instalada como **Codex Skills, Claude Code Skills, Antigravity Skills, OpenCode Skills e Hermes Agent Skills** sem duplicar instruções. Cada agente usa suas próprias ferramentas disponíveis de arquivos, shell, web, registries e MCP; a skill não exige API proprietária ou serviço pago.

| Agente | Invocação | Evidência real |
| --- | --- | --- |
| Codex CLI | `$frontend-motion` | Descoberta/expansão confirmadas; leitura de referências bloqueada pela aprovação do CLI registrado |
| Claude Code | `/frontend-motion` | Formato de descoberta oficialmente documentado; sem teste de execução |
| Antigravity CLI | `/frontend-motion` | Descoberta, expansão e leitura de referências testadas |
| Antigravity IDE | `/frontend-motion` | Raízes globais/projeto compartilhadas documentadas; sem teste de execução |
| OpenCode | `Use a skill frontend-motion…` | Descoberta oficial documentada; sem teste de execução |
| Hermes Agent | `/frontend-motion` | Suporte oficial documentado; sem teste de execução |

A origem é `Frontend-Motion/`; pasta instalada e nome de invocação são sempre `frontend-motion`. As [evidências e fontes oficiais](../docs/validation.md) delimitam essas afirmações. O badge acompanha validação dos instaladores, não certificação de execução de todos os agentes.

## Tecnologias e padrões de animação

| Stack | Critério de seleção |
| --- | --- |
| React / Next.js, JavaScript / TypeScript | Preservar limites e tipos existentes; isolar interações Motion em client boundaries pequenas no App Router |
| Motion React / Framer Motion | Reutilizar versões, molas e hooks instalados; coordenar presença e layout compartilhado sem impor migração |
| Tailwind CSS | Preservar tokens/utilitários e descoberta estática de classes; evitar transições amplas |
| CSS Animations/Transitions | Preferir em mudanças simples que não exigem biblioteca de orquestração |
| Web Animations API | Efeitos imperativos com detecção de suporte, cancelamento, limpeza e reversão do estado atual |
| Rive / Lottie | Assets reais licenciados `.riv` / `.json` por `@rive-app/react-canvas` / `lottie-react`, com fallback estático |

Padrões: drawers, accordions, diálogos, popovers, transições de páginas, dropdowns, tooltips, cards, listas, tabelas, botões, abas, skeletons, loaders, ícones, notificações, drag/swipe, scroll, entrada/saída/estado, vetores e componentes compartilhados. [Referência de padrões](references/animation-patterns.md).

## Catálogos de animação

| Fonte | Aplicação |
| --- | --- |
| [Motion Examples](https://motion.dev/examples) | Exemplos gratuitos de molas, gestos, scroll e layout |
| [Motion React documentation](https://motion.dev/docs/react) | Verificar APIs da versão instalada e integração |
| [Motion Primitives](https://motion-primitives.com/) | Padrões pequenos e combináveis de interação |
| [React Bits](https://reactbits.dev/) | Componentes expressivos e variantes JS/TS, CSS/Tailwind |
| [Magic UI](https://magicui.design/docs/components) | Textos, destaques, bordas e cards interativos |
| [Aceternity UI](https://ui.aceternity.com/components) | Interações ricas adaptadas ao design existente |
| [Rive Marketplace](https://rive.app/marketplace/) | Máquinas de estado vetoriais e assets interativos |
| [LottieFiles](https://lottiefiles.com/free-animations/) | Loaders vetoriais, ícones e feedback gratuitos |

A escolha considera adequação, compatibilidade, custo mobile e licença do item específico. Conteúdo pago/restrito não é obrigatório. Sem exemplo licenciado adequado ou ferramenta de pesquisa, o agente pode criar implementação própria e informar a limitação. [Política de fontes](references/sources.md).

## Como a skill funciona

```mermaid
flowchart LR
    A[Identificar componente] --> B[Analisar stack e animações reutilizáveis]
    B --> C[Pesquisar exemplos gratuitos relevantes]
    C --> D[Selecionar por adequação, custo e licença]
    D --> E[Adaptar e implementar no código]
    E --> F[Verificar interação, acessibilidade e desempenho]
    F --> G[Informar alterações e evidências reais]
```

O [entrypoint](SKILL.md) contém fluxo e escopo. [Fontes](references/sources.md), [padrões](references/animation-patterns.md) e [desempenho](references/performance.md) são referências separadas, carregadas conforme a tarefa. README, mídias e dependências de desenvolvimento não viram contexto obrigatório do agente. A estrutura permite carregamento progressivo; nenhuma economia de tokens foi medida.

## Desempenho e acessibilidade

- Priorizar `transform` e `opacity`; avaliar pintura de `clip-path` sem presumir aceleração por GPU.
- Evitar estado React por frame e escritas repetidas de geometria. Manter blur estático quando possível, virtualização e quantidade limitada de efeitos mobile.
- Preservar semântica nativa, alternativas por teclado, restauração de foco e primitivas acessíveis existentes.
- Respeitar reduced motion, inclusive mudanças durante a sessão. Desativar movimento espacial/decorativo mantendo feedback imediato.
- Tratar interrupção, reversão, cancelamento e desmontagem como caminhos normais; limpar observers, listeners e runtimes.
- Usar assets vetoriais reais licenciados. Informar o caminho exato de asset ausente e manter fallback funcional.

[Referência de desempenho e acessibilidade](references/performance.md). São requisitos de implementação, sem promessa de composição garantida, taxa universal de quadros ou auditoria concluída da aplicação do usuário.

## Exemplos de uso

```text
$frontend-motion Adicione uma mola reversível ao drawer do carrinho.
Preserve design, comportamento de Escape e restauração do foco.
```

```text
/frontend-motion Refatore estas abas com indicador compartilhado
usando layoutId. Preserve cores, teclado e API existente.
```

```text
Use frontend-motion para otimizar este reveal de scroll mobile.
Reutilize nossos hooks, respeite reduced motion e implemente no código.
```

```text
/frontend-motion Integre nosso ícone licenciado /assets/status.riv.
Reutilize o runtime Rive e forneça estado estático para reduced motion.
```

## Validação e decisões técnicas

A infraestrutura compartilhada valida pacote e caminhos de instalação. O laboratório acrescenta evidência de navegador para reversão/foco do drawer, abas por setas, feedback, preferência dinâmica de movimento e overflow mobile. [Execute os testes](examples/motion-lab/README.pt-BR.md) e consulte [evidências](docs/demonstrations.pt-BR.md).

O código demonstra a separação prática entre engenharia de agentes e frontend: política portável de tarefa, implementação adequada à stack, acessibilidade testável e distribuição multiplataforma. Arquitetura e CI ficam no [monorepo](../README.pt-BR.md#arquitetura), mantendo a skill independente da aplicação alvo.

## Roadmap e contribuição

Próximos passos devem ampliar testes dos padrões demonstrados, executar smoke tests reais em mais agentes quando disponíveis e refinar referências para versões suportadas. Exemplos adicionais devem resolver problemas concretos e incluir código reproduzível; não existe compromisso de implementar todos os componentes dos catálogos.

Consulte o [guia de contribuição](../CONTRIBUTING.pt-BR.md). Versionamento independente em `metadata.version`, [CHANGELOG.md](CHANGELOG.md) e tags `frontend-motion/v<version>`. Alterações de documentação não mudam silenciosamente o contrato de invocação.

## Licença

[MIT](LICENSE) para instruções, referências, laboratório e identidade originais. A gravação é produzida a partir do exemplo deste repositório. React, Motion, Vite, Playwright e materiais externos mantêm suas licenças. Nenhum asset de Rive/Lottie está empacotado; acesso gratuito não estabelece permissão de redistribuição.
