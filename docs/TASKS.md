# TASKS — Quadro de tarefas da MINA INFINITA

Este é o canal oficial de comunicação entre os três agentes. Toda tarefa precisa de
id, objetivo, responsável, arquivos envolvidos, dependência, critério de conclusão,
teste e status.

Status possíveis: `A fazer`, `Em andamento`, `Bloqueada`, `Em revisão`, `Concluída`.

## Fase 1 — Fundação

| ID | Tarefa | Responsável | Depende de | Status |
| --- | --- | --- | --- | --- |
| F1-01 | Diagnosticar o PC 3 | PC 3 | — | Concluída |
| F1-02 | Criar o repositório mina-infinita no GitHub | PC 1 | — | Em andamento |
| F1-03 | Convidar colaboradores | PC 1 | F1-02 | A fazer |
| F1-04 | Criar branches main e development | PC 1 | F1-02 | A fazer |
| F1-05 | Escrever CLAUDE.md e documentação oficial | PC 1 | F1-02 | Em revisão |
| F1-06 | Diagnosticar o PC 1 | PC 1 | — | A fazer |
| F1-07 | Diagnosticar o PC 2 | PC 2 | — | A fazer |
| F1-08 | Configurar ambiente Roblox Studio | PC 2 | F1-02 | A fazer |
| F1-09 | Avaliar e configurar Rojo | PC 2 | F1-08 | A fazer |
| F1-10 | Configurar Blender para escala Roblox | PC 3 | — | Em andamento |
| F1-11 | Escrever ASSET_GUIDE.md | PC 3 | — | Em revisão |
| F1-12 | Primeira versão do Control Center | PC 1 | F1-05 | A fazer |

## Detalhamento das tarefas em andamento

### F1-02 — Criar o repositório
- **Objetivo:** repositório `mina-infinita` existindo no GitHub, público, com os
  colaboradores convidados.
- **Arquivos envolvidos:** todo o repositório.
- **Critério de conclusão:** os três PCs conseguem clonar.
- **Teste:** `git clone` funciona em pelo menos dois computadores diferentes.
- **Bloqueia:** F1-03, F1-04, F1-05, F1-08, F1-12.

### F1-10 — Configurar Blender para escala Roblox
- **Objetivo:** Blender configurado para modelar em studs e exportar na escala certa.
- **Arquivos envolvidos:** `docs/ASSET_GUIDE.md`, `assets/Blender/`.
- **Critério de conclusão:** um cubo de 4 studs feito no Blender chega ao Studio
  com 4 studs.
- **Teste:** importar o cubo no Studio e medir ao lado de um avatar.

### F1-11 — Escrever ASSET_GUIDE.md
- **Objetivo:** padrões de escala, polígonos, materiais, cor e nomenclatura escritos
  para as outras duas pessoas seguirem.
- **Critério de conclusão:** outra pessoa consegue exportar um asset correto só
  lendo o documento.

## Dependências entre agentes

| Quem precisa | Do quê | De quem | Status |
| --- | --- | --- | --- |
| PC 2 e PC 3 | Endereço do repositório para clonar | PC 1 | Pendente |
| PC 2 | Modelos 3D em `assets/` para substituir os blocos do protótipo | PC 3 | Pendente |
| PC 3 | Confirmação de que a escala dos assets funciona no jogo | PC 2 | Pendente |
| PC 1 | Relatório de diagnóstico de cada PC | PC 2 e PC 3 | PC 3 entregue |
