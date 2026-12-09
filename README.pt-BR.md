# frontend-motion

[English](README.md) · MIT · v1.0.0

Skill universal no padrão [Agent Skills](https://agentskills.io/specification), especializada exclusivamente em criar, implementar, refatorar e otimizar animações de frontend. A implementação canônica está em [skills/frontend-motion/SKILL.md](skills/frontend-motion/SKILL.md); os adaptadores de instalação não duplicam instruções por agente.

A skill altera efetivamente o código solicitado, preserva identidade visual e regras de negócio, reutiliza padrões existentes, pesquisa exemplos gratuitos e valida acessibilidade e desempenho com as ferramentas disponíveis. Não aciona automaticamente outras skills e não exige APIs proprietárias, MCP específico ou serviços pagos.

## Funcionalidades e tecnologias

React, Next.js, TypeScript, JavaScript, Tailwind CSS, Motion (`motion/react`), Framer Motion já instalado, física de mola, AnimatePresence, layout/layoutId, Rive (`@rive-app/react-canvas`), Lottie (`lottie-react`), CSS Animations/Transitions e Web Animations API. A tecnologia acompanha a stack existente, sem impor migração.

Suporta drawers, accordions, diálogos, popovers, transições de páginas, dropdowns, tooltips, cards, listas, tabelas, botões, abas, skeletons, loaders, ícones, notificações, drag/swipe, scroll, transições de estado/entrada/saída, vetores e componentes compartilhados. As referências de [padrões](skills/frontend-motion/references/animation-patterns.md), [desempenho e acessibilidade](skills/frontend-motion/references/performance.md) e [fontes](skills/frontend-motion/references/sources.md) são carregadas sob demanda.

Catálogos permanentes: [Motion Examples](https://motion.dev/examples), [Motion React](https://motion.dev/docs/react), [Motion Primitives](https://motion-primitives.com/), [React Bits](https://reactbits.dev/), [Magic UI](https://magicui.design/docs/components), [Aceternity UI](https://ui.aceternity.com/components), [Rive Marketplace](https://rive.app/marketplace/) e [LottieFiles](https://lottiefiles.com/free-animations/). Seleção por relevância, compatibilidade, custo e licença. Sem acesso web ou modelo adequado, cria uma implementação própria e informa a limitação.

## Instalação

Requisitos: Git e Python 3.10+. No Windows, o launcher `py` é aceito. PyYAML é necessário para validação e leitura de configurações YAML existentes do Hermes: `python -m pip install -r scripts/requirements-dev.txt` (Windows: `py -3 -m pip`). A instalação da skill de texto não depende de Node ou de bibliotecas de animação.

Clone uma vez e mantenha o checkout em local estável:

```sh
git clone https://github.com/91wallace/frontend-motion-skill.git
cd frontend-motion-skill
```

Windows PowerShell:

```powershell
./scripts/install.ps1 install --agent all
```

Linux / macOS:

```sh
bash scripts/install.sh install --agent all
```

Instalação individual: substitua `all` por `codex`, `antigravity`, `claude`, `opencode` ou `hermes`. Repita `--agent` para selecionar vários. Antigravity CLI e IDE compartilham a instalação. O padrão sem `--agent` é instalar nas cinco famílias.

| Agente | Raiz global padrão | Raiz por projeto |
| --- | --- | --- |
| Codex CLI | `~/.agents/skills` | `.agents/skills` |
| Antigravity CLI / IDE | `~/.gemini/config/skills` | `.agents/skills` |
| Claude Code | `~/.claude/skills` | `.claude/skills` |
| OpenCode | `~/.config/opencode/skills` | `.opencode/skills` |
| Hermes Agent | `~/.hermes/skills` | `.hermes/skills` |

Cada raiz recebe `frontend-motion/`. Instalação por projeto e opções:

```sh
bash scripts/install.sh install --agent all --project /caminho/do/repositorio
bash scripts/install.sh status --agent all --dry-run
bash scripts/install.sh install --agent codex --copy
bash scripts/install.sh install --agent hermes --target hermes=/caminho/do/perfil/skills
```

Os mesmos argumentos funcionam em `./scripts/install.ps1` e `python scripts/install.py`. No Windows use caminhos Windows entre aspas; também pode executar `py -3 scripts/install.py`.

A instalação prioriza links simbólicos para o checkout canônico. Se o sistema não permitir links, usa cópia gerenciada; `--copy` força esse modo. Manifestos permitem sincronizar cópias e identificar alterações locais. Repetir instalação é idempotente. Instalações preexistentes não gerenciadas e arquivos modificados são preservados e informados: faça backup e resolva a colisão explicitamente. Somente a pasta verificada desta skill é removida; outras skills e configurações são preservadas.

OpenCode reutiliza `.agents/skills` ou `.claude/skills`; Hermes reutiliza `.agents/skills` no projeto e raízes externas configuradas. O instalador evita uma pasta nativa adicional quando há instalação reconhecida existente ou planejada. Na instalação universal, OpenCode ainda poderá enxergar o mesmo conteúdo pelas raízes necessárias a Codex e Claude; ambas apontam para instruções idênticas. Cópias divergentes interrompem a verificação antes das alterações. Instalações globais e por projeto seguem a precedência de cada agente.

## Perfis e caminhos alternativos

Reconhece `CLAUDE_CONFIG_DIR`, `HERMES_HOME`, `XDG_CONFIG_HOME`, `OPENCODE_CONFIG_DIR` e `OPENCODE_CONFIG`. Inspeciona fontes locais do OpenCode em JSON/JSONC (array e `skills.paths` legado) e `skills.create_dir` / `skills.external_dirs` do Hermes, reutilizando instalações existentes. Detecta raízes legadas existentes do Antigravity CLI (`~/.gemini/antigravity-cli/skills`, `~/.gemini/skills`) e IDE (`~/.gemini/antigravity/skills`). Para compartilhar entre CLI e IDE, prefira a raiz padrão atual.

A raiz de skills de usuário documentada para Codex é `~/.agents/skills`, independente dos perfis de configuração em `CODEX_HOME`. Selecione o perfil antes de instalar, pela variável oficial do agente, ou informe `--target AGENTE=RAIZ_DE_SKILLS` para uma raiz já configurada para descoberta. Esse parâmetro não torna qualquer pasta reconhecível. O instalador não adivinha perfis inativos nem edita políticas, configurações, confiança, plugins, catálogos de URLs ou manifestos de descoberta. Para manifestos complexos do Antigravity, fontes do OpenCode ou `--add-dir` do Claude, consulte as fontes ativas e indique a raiz explicitamente. Revise os destinos com `status --dry-run`.

No Hermes, descoberta por projeto exige raiz Git e `hermes skills trust` executado no projeto; a instalação não concede confiança silenciosamente. Reinicie/recarregue o agente após instalar; no Antigravity CLI também existe `/skills reload`. Versão, políticas e caminhos personalizados podem afetar a descoberta.

## Atualização e desinstalação

```sh
git pull --ff-only
bash scripts/install.sh update --agent all
bash scripts/install.sh uninstall --agent all
```

No Windows substitua `bash scripts/install.sh` por `./scripts/install.ps1`. Repita `--project`, `--target` e o ambiente de perfil usados na instalação. Links refletem imediatamente mudanças do checkout; cópias sincronizam no update. Desinstale antes de mover/apagar o checkout, pois a propriedade dos links é verificada contra a origem canônica. Cópias com alterações locais são preservadas no update e uninstall: salve as alterações e restaure os arquivos/manifesto original ou remova manualmente a instalação específica após backup. Nenhuma limpeza de pastas alheias é executada.

## Invocação e exemplos

| Agente | Invocação |
| --- | --- |
| Codex CLI | `$frontend-motion Anime o drawer existente preservando seu design.` |
| Antigravity CLI / IDE | `/frontend-motion Anime o drawer existente preservando seu design.` |
| Claude Code | `/frontend-motion Anime o drawer existente preservando seu design.` |
| OpenCode | Peça: `Use a skill frontend-motion para animar o drawer existente.` |
| Hermes Agent | `/frontend-motion Anime o drawer existente preservando seu design.` |

Exemplos: “Adicione uma mola reversível ao carrinho, preservando Escape e foco”; “Use layoutId no indicador destas abas sem mudar cores”; “Otimize o reveal no scroll mobile respeitando reduced motion”; “Integre este ícone Rive local licenciado com sua máquina de estados”. Se um asset vetorial estiver ausente, a skill informa o caminho exato esperado e mantém fallback estático; não declara a animação concluída com um asset inexistente.

## Validação e compatibilidade

```sh
python -m pip install -r scripts/requirements-dev.txt
python scripts/validate.py
python -m unittest discover -s scripts -p 'test_*.py' -v
python scripts/validate.py --links
```

`--links` consulta URLs e informa falhas remotas como avisos, pois CDNs, login e limites podem bloquear robôs. `--strict-links` torna essas falhas fatais. Erros de estrutura, YAML e referências locais sempre falham. GitHub Actions executa matriz Windows/Linux/macOS com testes isolados de instalação e dos wrappers; Linux também verifica links externos. Consulte [evidências de validação](docs/validation.md) para resultados realmente executados. Compatibilidade de formato não equivale a teste de execução bem-sucedido.

Documentação oficial consultada em 2026-12-09: [Agent Skills](https://agentskills.io/specification), [Codex](https://developers.openai.com/codex/skills/), [Antigravity skills](https://antigravity.google/docs/skills/), [Antigravity discovery](https://antigravity.google/docs/customization-discovery/), [Claude skills](https://code.claude.com/docs/en/skills), [Claude settings](https://code.claude.com/docs/en/settings), [OpenCode skills](https://opencode.ai/docs/skills/), [OpenCode config](https://opencode.ai/docs/config/) e [Hermes](https://hermesagent.com/docs/user-guide/features/skills).

## Licença e terceiros

[MIT](LICENSE) para esta skill, scripts e documentação original. Nenhum código ou asset dos catálogos está empacotado. Snippets, bibliotecas, fontes e assets selecionados mantêm suas licenças específicas; verifique cada item e preserve atribuições exigidas. Acesso gratuito não significa licença MIT ou redistribuição irrestrita.
