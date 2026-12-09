# Como contribuir

[English](CONTRIBUTING.md)

Contribuições devem resolver um fluxo concreto de agente ou melhorar um existente. Abra uma issue para discutir mudanças amplas; correções pequenas podem ir diretamente a pull request. Não inclua segredos, dados privados de projetos, caminhos pessoais ou assets com licença incerta.

## Desenvolvimento local

1. Faça fork/clone e crie uma branch com escopo definido.
2. Instale dependências Python: `python -m pip install -r scripts/requirements-dev.txt`.
3. Preserve instruções canônicas por skill. Não crie duplicatas por agente nem ferramentas proprietárias obrigatórias.
4. Execute `python scripts/validate.py` e `python -m unittest discover -s scripts -p 'test_*.py' -v`.
5. Execute os testes do exemplo afetado quando seu código mudar. [Laboratório Frontend Motion](Frontend-Motion/examples/motion-lab/README.pt-BR.md).
6. Atualize inglês e português juntos. Descreva testes reais e limitações relevantes no PR.

## Adicionar ou evoluir uma skill

Use uma pasta filha imediata com `SKILL.md`, `README.md`, `README.pt-BR.md`, `CHANGELOG.md` e `LICENSE`, além das referências/recursos necessários. `name` no frontmatter deve ser único e em kebab-case minúsculo; `metadata.version` é uma versão semântica entre aspas. A pasta de origem corresponde ao nome sem distinção de maiúsculas; a instalada deve corresponder exatamente. A descoberta é automática, mas atualize os dois catálogos para leitores humanos.

Mantenha o entrypoint conciso e referências progressivas. Teste comportamentos observáveis ou invariantes frágeis de manutenção. Fixtures de skills adicionais só devem existir em diretórios temporários; não versione pacotes fictícios. Incremente a versão da skill afetada quando comportamento/contrato mudar e registre no changelog. Tags seguem `<skill-name>/v<version>`.

## Demonstrações e evidências

Versione a implementação real e os comandos de reprodução antes de anunciar uma demo. Mantenha mídia pequena, forneça alternativa estática e explique a captura. Não invente usuários, downloads, benchmarks, certificação de acessibilidade ou testes em agentes. Diferencie documentação oficial e testes executados.

## Licença

Contribuições seguem [MIT](LICENSE), preservando avisos exigidos de terceiros. Verifique fonte e licença do item antes de adaptar exemplos; visibilidade em marketplace não autoriza redistribuição.
