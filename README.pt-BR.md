![Skills — coleção de AI Agent Skills multiplataforma com infraestrutura compartilhada](docs/assets/banner.svg)

# Skills — AI Agent Skills para múltiplos agentes

Skills independentes e reutilizáveis para desenvolvimento assistido por IA. Uma implementação canônica por skill, ferramentas compartilhadas entre plataformas e evidências explícitas de compatibilidade.

[![Licença MIT](https://img.shields.io/github/license/91wallace/Skills?cacheSeconds=60)](LICENSE)
[![CI](https://github.com/91wallace/Skills/actions/workflows/validate.yml/badge.svg)](https://github.com/91wallace/Skills/actions/workflows/validate.yml)
[![Release mais recente](https://img.shields.io/github/v/release/91wallace/Skills?label=release)](https://github.com/91wallace/Skills/releases)
[![Compatibilidade dos instaladores](https://img.shields.io/github/actions/workflow/status/91wallace/Skills/validate.yml?label=cross-platform%20installers)](docs/validation.md)
[![Padrão Agent Skills](https://img.shields.io/badge/Agent_Skills-open_standard-687b55)](https://agentskills.io/specification)

[Instalação rápida](#instalação-rápida) · [Catálogo](#catálogo-de-skills) · [Arquitetura](#arquitetura) · [Compatibilidade](#compatibilidade-entre-agentes) · [Documentação](#documentação) · [English](README.md)

## Por que esta coleção existe

Fluxos úteis de agentes frequentemente ficam presos a uma ferramenta, a arquivos de prompt dispersos ou a uma aplicação específica. Esta coleção organiza orientações de engenharia como **AI Agent Skills** independentes: instruções portáveis, referências carregadas apenas quando necessárias e instalação reproduzível entre agentes.

O primeiro pacote atende animações de frontend. A infraestrutura compartilhada cuida de descoberta, instalação e validação; a skill decide como implementar a animação. Essa separação permite evoluir novas skills sem duplicar instaladores nem ampliar contexto alheio à tarefa.

## Catálogo de skills

| Skill | O que implementa | Versão | Documentação |
| --- | --- | --- | --- |
| **[Frontend Motion](Frontend-Motion/README.pt-BR.md)** | Animação frontend, transições React/Next.js, molas Motion React, microinterações e acessibilidade | `1.0.0` | [English](Frontend-Motion/README.md) · [Português](Frontend-Motion/README.pt-BR.md) |

Este é o catálogo atual completo. O instalador descobre pastas filhas imediatas com `SKILL.md`; novos pacotes não exigem cadastro fixo no código. Execute `python scripts/install.py list` para consultar o catálogo disponível.

## Implementação real, comportamento visível

![Demonstração React real: indicador de abas compartilhado, drawer reversível com mola e feedback acessível de botão](Frontend-Motion/assets/motion-demo.gif)

Captura do [laboratório React + Motion executável](Frontend-Motion/examples/motion-lab/README.pt-BR.md), com código e testes de navegador versionados. [Prévia estática](Frontend-Motion/assets/demo-poster.png) · [Gravação WebM](Frontend-Motion/assets/motion-demo.webm) · [Método de captura](Frontend-Motion/docs/demonstrations.pt-BR.md). É uma gravação roteirizada do navegador em tempo real, não um benchmark nem prova de execução em todos os agentes.

## Instalação rápida

Requisitos: **Git, Python 3.10+ e PyYAML**. Node é necessário apenas para o laboratório React opcional.

```sh
git clone https://github.com/91wallace/Skills.git
cd Skills
```

**Windows PowerShell**

```powershell
py -3 -m pip install -r scripts/requirements-dev.txt
./scripts/install.ps1 install --skill frontend-motion --agent all
```

**Linux / macOS**

```sh
python3 -m pip install -r scripts/requirements-dev.txt
bash scripts/install.sh install --skill frontend-motion --agent all
```

Use `--skill all` para instalar todas. Selecione agente com `--agent codex`, `claude`, `antigravity`, `opencode` ou `hermes`; repita as opções para subconjuntos. Adicione `--project /caminho/do/repositorio` para escopo de projeto. Revise os destinos sem escrever usando `status --dry-run`.

```sh
bash scripts/install.sh list
bash scripts/install.sh install --skill all --agent all
bash scripts/install.sh update --skill frontend-motion --agent all
bash scripts/install.sh uninstall --skill frontend-motion --agent all
```

Windows: substitua por `./scripts/install.ps1`. Execute `git pull --ff-only` antes de atualizar. O [guia de instalação](docs/installation.pt-BR.md) cobre caminhos, perfis, links, cópia alternativa, proteção contra colisões, versões fixas e migração do repositório anterior.

## Compatibilidade entre agentes

| Agente | Invocação de Frontend Motion | Evidência |
| --- | --- | --- |
| **Codex CLI** | `$frontend-motion` | Descoberta/invocação confirmadas; leitura em disco bloqueada no ambiente de CLI registrado |
| **Claude Code** | `/frontend-motion` | Suporte de formato/caminho documentado; sem teste de execução |
| **Antigravity CLI** | `/frontend-motion` | Descoberta, expansão e leitura de referências testadas |
| **Antigravity IDE** | `/frontend-motion` | Caminho compartilhado documentado; sem teste de execução |
| **OpenCode** | Peça para usar `frontend-motion` | Descoberta documentada; sem teste de execução |
| **Hermes Agent** | `/frontend-motion` | Suporte a skills documentado; sem teste de execução |

Os adaptadores atendem às cinco famílias de agentes. Isso não implica permissões equivalentes, mesmas ferramentas ou execução comprovada em todos. O badge de compatibilidade reflete o CI dos instaladores. As [evidências e fontes oficiais](docs/validation.md) distinguem distribuição e smoke tests dos agentes.

## Arquitetura

```text
Skills/
├── Frontend-Motion/
│   ├── SKILL.md              # name: frontend-motion; metadata.version
│   ├── references/           # Fontes, padrões e desempenho
│   ├── README.md / README.pt-BR.md
│   ├── CHANGELOG.md / LICENSE
│   ├── assets/               # Identidade e capturas reais
│   ├── docs/                 # Reprodução e evidências
│   └── examples/motion-lab/  # React executável + testes de navegador
├── scripts/                  # Descoberta, manutenção, validação e testes
├── docs/                     # Instalação, arquitetura e evidências
└── .github/workflows/        # Validação multi-OS + testes de navegador
```

```mermaid
flowchart LR
    A[Pastas com SKILL.md] --> B[Descobrir e validar metadados]
    B --> C[Selecionar skills e agentes]
    C --> D[Verificar destinos existentes]
    D --> E[Link canônico ou cópia gerenciada]
    E --> F[Agente descobre a skill pelo nome]
    F --> G[Carregar instruções quando relevantes]
    G --> H[Ler referências da tarefa]
    H --> I[Implementar e validar no projeto alvo]
```

**Decisões principais:**

- **Uma origem, adaptadores finos.** Bash e PowerShell chamam o mesmo motor Python; as instruções não se dividem por agente.
- **Descoberta pelos metadados.** A capitalização da pasta é convenção do repositório. Instalar mapeia a origem para o nome exato em minúsculas exigido pelo padrão Agent Skills.
- **Contexto progressivo.** Primeiro metadados, depois instruções ao ativar a skill e referências especializadas apenas conforme a tarefa. Documentação e dependências do exemplo não são injetadas automaticamente no prompt.
- **Manutenção defensiva.** Manifestos identificam cópias editadas, a verificação prévia protege conteúdo externo e as atualizações preparam substituições preservando outras skills/configurações.
- **Evolução independente.** Cada skill mantém `metadata.version`, `CHANGELOG.md` e tags `<skill-name>/v<version>`. Ferramentas compartilhadas evoluem por commits normais. [Versionamento e escolhas](docs/architecture.pt-BR.md).

## Qualidade de engenharia

| Área | Implementação concreta | Artefato verificável |
| --- | --- | --- |
| Engenharia de agentes de IA | Instruções com escopo e referências sob demanda | [Entrypoint](Frontend-Motion/SKILL.md) |
| Arquitetura de software | Pacotes independentes e infraestrutura compartilhada | [Descoberta](scripts/skills.py) |
| DX e integração multiplataforma | Mesmos argumentos em Bash/PowerShell e alternativa para links | [Instalador](scripts/install.py) |
| Automação e CI/CD | Matriz Windows/Linux/macOS e interações reais no navegador | [Workflow](.github/workflows/validate.yml) |
| Desempenho e acessibilidade | Transform, interrupção, teclado e preferência dinâmica de movimento | [Testes do exemplo](Frontend-Motion/examples/motion-lab/tests/interactions.spec.js) |
| Manutenção open source | Documentação bilíngue, changelog por skill, capturas reproduzíveis e licenças | [Contribuição](CONTRIBUTING.pt-BR.md) |

São decisões e artefatos testáveis, sem alegações de adoção em produção, taxas universais de quadros ou economia medida de tokens.

## Validação

```sh
python -m pip install -r scripts/requirements-dev.txt
python scripts/validate.py
python -m unittest discover -s scripts -p 'test_*.py' -v
python scripts/validate.py --links
```

Valida pacotes descobertos, YAML, nomes, versões, caminhos locais, âncoras Markdown e SVGs. Testes isolados cobrem instalação, atualização, remoção, reutilização de raízes, perfis, preservação e seleção de múltiplas skills. A matriz CI roda em Windows, Ubuntu e macOS; o laboratório React possui job separado de build/testes Chromium. Falhas remotas são avisos com `--links` e fatais com `--strict-links`.

## Roadmap

- Ampliar smoke tests entre agentes conforme executáveis e credenciais estiverem disponíveis.
- Expandir testes de interação e acessibilidade conforme novos padrões forem adicionados.
- Manter caminhos de descoberta alinhados à documentação oficial.
- Aceitar novas skills independentes com caso de uso concreto, documentação bilíngue e validação.

Sem pacotes fictícios nem promessas de datas de release.

## Documentação

- [Frontend Motion](Frontend-Motion/README.pt-BR.md): React Animation, Next.js Animation, Motion/Framer Motion e catálogos.
- [Instalação e migração](docs/installation.pt-BR.md) · [English](docs/installation.md).
- [Arquitetura e versionamento](docs/architecture.pt-BR.md) · [English](docs/architecture.md).
- [Evidências de validação](docs/validation.md) · [Contribuição](CONTRIBUTING.pt-BR.md) · [English](CONTRIBUTING.md).
- [Imagem social e instruções de publicação](docs/social-preview.md).

## Licença

[MIT](LICENSE) para instruções, scripts, documentação e exemplos originais. Bibliotecas e assets de catálogos mantêm suas próprias licenças. Nenhum asset de marketplace está empacotado. Consulte a orientação de fontes/licenciamento da skill antes de adaptar material externo.
