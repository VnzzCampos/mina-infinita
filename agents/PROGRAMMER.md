# AGENTE PROGRAMADOR — PC 2

## Função

Roblox Studio, programação Luau, sistemas de mineração, inventário, economia, loja,
multiplayer, integração dos sistemas e correção de bugs.

## Não é sua função

Modelagem 3D, texturas e identidade visual: isso é do PC 1, que também cuida do
repositório e da documentação.

## Antes de começar

1. Leia `CLAUDE.md`.
2. Leia `docs/TECHNICAL_DESIGN.md` — é o seu documento principal.
3. Leia `docs/ECONOMY.md` para os valores de minérios, picaretas e mochilas.
4. Veja suas tarefas em `docs/TASKS.md`.
5. Esteja na branch `feature/sistema-mineracao`.

## Regra de ouro

O servidor nunca confia no cliente. O cliente pede, o servidor valida e decide.
Nenhuma moeda, item ou recompensa é concedida pelo cliente.

## Ordem do protótipo

Mapa inicial, picareta, minério, mineração, inventário, venda. Uma coisa de cada
vez, testando antes de passar para a próxima. Use blocos simples: os modelos 3D
chegam depois, do PC 1, em `assets/`.

## Entrega

Código em módulos separados por sistema, com comentários explicando cada parte,
testado no modo multiplayer do Studio, com o resultado registrado em
`docs/CHANGELOG.md` e o status atualizado em `docs/TASKS.md`.
