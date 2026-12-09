# Arquitetura e versionamento independente

[English](architecture.md) · [Coleção](../README.pt-BR.md)

## Limite do pacote

Cada pasta filha imediata com `SKILL.md` é um pacote independente. Mantém instruções, referências, READMEs em inglês/português, changelog, licença e recursos. O primeiro pacote é `Frontend-Motion/`; não existem pastas de skills vazias ou especulativas. A infraestrutura compartilhada fica em `scripts/` e `.github/workflows/` na raiz.

`scripts/skills.py` descobre pacotes, interpreta YAML rejeitando chaves duplicadas, exige nomes únicos em minúsculas e `metadata.version` semântico, e retorna os metadados. A pasta de origem corresponde ao nome sem distinção de maiúsculas. O instalador normaliza a pasta publicada para o nome exato (`frontend-motion`), atendendo à exigência do padrão Agent Skills na fronteira de descoberta do agente. A capitalização do monorepo é uma convenção de empacotamento, não uma alegação de que agentes aceitam qualquer capitalização.

## Manutenção

Adaptadores Bash/PowerShell localizam Python e encaminham argumentos idênticos. Python descobre pacotes e resolve raízes dos agentes selecionados. Todos os destinos são verificados antes das escritas. Conteúdo externo, cópias divergentes ou arquivos gerenciados editados bloqueiam alterações. Raízes compartilhadas reconhecidas reduzem cópias nativas desnecessárias.

Links preservam uma única origem canônica ativa. Cópias excluem desenvolvimento/cache/build e recebem manifesto de hashes. Atualizações preparam a substituição com restauração por destino. Não há promessa de transação global entre destinos, perfis ou skills. Configurações são lidas para descoberta relevante, mas não reescritas.

Manifestos antigos de cópia do Frontend Motion são aceitos. Links de outro checkout, inclusive o anterior, devem ser desinstalados com o instalador que os criou. Isso evita inferir propriedade apenas pelo nome conhecido da pasta.

## Limite de contexto

Apenas nome e descrição participam da descoberta inicial. O fluxo é carregado ao selecionar a skill. Referências são orientadas pela tarefa, sem inclusão integral obrigatória. Documentação e exemplos executáveis ficam disponíveis sem exigir leitura pelo agente. A estrutura limita contexto desnecessário, sem alegar benchmark de tokens.

## Versões e releases

- Cada skill mantém versão semântica em `SKILL.md` → `metadata.version` e seu próprio `CHANGELOG.md`.
- Tags seguem `<skill-name>/v<version>`, por exemplo `frontend-motion/v1.0.0`.
- Alterar comportamento/contrato atualiza versão e changelog da skill afetada; mudanças em outras skills não exigem esse incremento.
- Infraestrutura compartilhada é identificada por commits; não há versões fictícias de pacotes por agente.
- Tags Git identificam um commit completo do repositório. Para fixar skills instaladas em commits diferentes, use clones separados. O instalador não apresenta um único checkout como se pudesse conter várias revisões do mesmo caminho.

Para adicionar uma skill real, crie um pacote com caso de uso concreto e os arquivos exigidos, execute os testes, atualize os dois catálogos e publique sua tag quando pronta. A descoberta é automática; o catálogo escrito por humanos continua sendo documentação revisada, não uma página promocional gerada sem revisão.

## Limites de verificação

Testes do pacote não comprovam qualidade do raciocínio de um agente. CI dos instaladores não comprova descoberta em todos os runtimes. Testes de navegador demonstram o exemplo versionado, não todas as saídas possíveis da skill. A documentação deve explicitar essas diferenças.
