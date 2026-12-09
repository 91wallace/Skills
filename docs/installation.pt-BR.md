# Instalação e manutenção

[English](installation.md) · [Coleção](../README.pt-BR.md)

## Requisitos

Git, Python 3.10+ e PyYAML. Instale a dependência compartilhada uma vez:

```sh
python -m pip install -r scripts/requirements-dev.txt
```

Windows: use `py -3 -m pip` quando `python` não estiver no PATH. Node e bibliotecas de animação **não** são requisitos de instalação: servem apenas aos exemplos opcionais das skills.

## Seleção de skills e agentes

```sh
git clone https://github.com/91wallace/Skills.git
cd Skills
python -m pip install -r scripts/requirements-dev.txt
bash scripts/install.sh list
bash scripts/install.sh install --skill frontend-motion --agent codex
bash scripts/install.sh install --skill all --agent all
```

Windows PowerShell:

```powershell
py -3 -m pip install -r scripts/requirements-dev.txt
./scripts/install.ps1 list
./scripts/install.ps1 install --skill frontend-motion --agent codex
./scripts/install.ps1 install --skill all --agent all
```

Repita `--skill` ou `--agent` para selecionar subconjuntos. O padrão inclui todas as skills descobertas e as cinco famílias de agentes. Nome da skill e nome da pasta de origem são aceitos sem distinção de maiúsculas. `antigravity` cobre CLI e IDE por uma única localização compartilhada.

## Raízes globais e por projeto

| Agente | Raiz global | Raiz por projeto |
| --- | --- | --- |
| Codex CLI | `~/.agents/skills` | `.agents/skills` |
| Antigravity CLI / IDE | `~/.gemini/config/skills` | `.agents/skills` |
| Claude Code | `~/.claude/skills` | `.claude/skills` |
| OpenCode | `~/.config/opencode/skills` | `.opencode/skills` |
| Hermes Agent | `~/.hermes/skills` | `.hermes/skills` |

A pasta instalada sempre corresponde ao nome do frontmatter, por exemplo `frontend-motion/`. O instalador mapeia a pasta de origem `Frontend-Motion/` para esse nome compatível com o padrão. Não copie diretamente a pasta com maiúsculas para uma raiz de skills de agente.

```sh
bash scripts/install.sh install --skill frontend-motion --agent all --project /caminho/do/repositorio
bash scripts/install.sh status --skill all --agent all --dry-run
bash scripts/install.sh install --skill frontend-motion --agent codex --copy
bash scripts/install.sh install --skill frontend-motion --agent hermes --target hermes=/caminho/do/perfil/skills
```

Windows: use `./scripts/install.ps1` com os mesmos argumentos e caminhos Windows entre aspas. Invocar `python scripts/install.py` ou `py -3 scripts/install.py` é equivalente.

## Origem canônica e atualizações seguras

Mantenha o clone em localização estável. Links simbólicos apontam para a pasta canônica de cada skill. Quando o sistema não permite links, o instalador cria cópia sincronizável com manifesto de hashes; `--copy` força essa alternativa. Caches, `node_modules`, builds e metadados Git ficam fora das cópias gerenciadas. Podem ser vistos pelos links, mas nunca são carregados automaticamente como contexto da skill.

Todos os destinos selecionados são verificados antes das alterações. Conteúdo externo ou modificado interrompe o plano antes das escritas. Cada atualização de cópia é preparada separadamente e restaura a versão anterior se a substituição falhar; isso **não** constitui transação entre diretórios quando uma falha do sistema interrompe várias skills. Repetir a operação completa destinos não modificados de forma idempotente. A desinstalação remove somente uma pasta gerenciada verificada, preservando outras skills e configurações.

OpenCode reutiliza `.agents/skills` ou `.claude/skills`; Hermes reutiliza `.agents/skills` no projeto e raízes externas configuradas. Nenhuma cópia nativa adicional é criada quando uma origem reconhecida existente/planejada atende ao agente. Na instalação universal, o mesmo conteúdo continua visível pelas raízes necessárias separadamente a Codex e Claude. Cópias divergentes exigem resolução explícita. Instalações globais e por projeto podem coexistir conforme a precedência do agente.

```sh
git pull --ff-only
bash scripts/install.sh update --skill frontend-motion --agent all
bash scripts/install.sh uninstall --skill frontend-motion --agent all
```

Repita `--project`, `--target` e ambiente do perfil usados na instalação. Links refletem alterações do checkout imediatamente; cópias sincronizam no update. Para fixar versão, selecione a tag antes de instalar/atualizar: `git checkout frontend-motion/v1.0.0`. Uma tag fixa todo o checkout do monorepo; use clones separados para manter skills instaladas seguindo commits diferentes ao mesmo tempo. Não mova/apague o clone antes de desinstalar seus links.

## Perfis e caminhos alternativos

Reconhece `CLAUDE_CONFIG_DIR`, `HERMES_HOME`, `XDG_CONFIG_HOME`, `OPENCODE_CONFIG_DIR` e `OPENCODE_CONFIG`. Inspeciona fontes locais JSON/JSONC do OpenCode (array e `skills.paths` legado) e `skills.create_dir` / `skills.external_dirs` do Hermes, reutilizando instalações existentes. Raízes legadas existentes do Antigravity são detectadas em `~/.gemini/antigravity-cli/skills`, `~/.gemini/skills` e `~/.gemini/antigravity/skills`; prefira a raiz atual compartilhada para CLI e IDE.

A raiz de skills de usuário do Codex é independente dos perfis de configuração em `CODEX_HOME`. Defina o ambiente do perfil ativo antes de instalar ou use `--target AGENTE=RAIZ_DE_SKILLS` para uma pasta que o agente já reconheça. Esse parâmetro não configura descoberta. Perfis inativos, manifestos complexos, políticas de plugins, catálogos de URLs e configurações corporativas não são reescritos. Consulte as fontes ativas e informe a raiz explicitamente quando necessário.

Skills por projeto no Hermes exigem raiz Git e `hermes skills trust` no projeto; instalar não concede confiança. Reinicie/recarregue os agentes; Antigravity CLI também aceita `/skills reload`.

## Migração de frontend-motion-skill

O repositório e as releases anteriores permanecem como histórico. Desinstale links antigos usando o instalador do checkout antigo antes de trocar o clone. O novo instalador preserva intencionalmente links de outro checkout como externos. Cópias não modificadas com o manifesto original `.frontend-motion-install.json` são reconhecidas para atualização/desinstalação; cópias editadas continuam protegidas. Faça backup e resolva colisões explicitamente. Nunca execute exclusões amplas sobre a raiz de skills de um agente.
