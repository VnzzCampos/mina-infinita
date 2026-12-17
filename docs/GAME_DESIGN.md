# GAME DESIGN — MINA INFINITA

## Conceito

Os jogadores exploram uma mina gigantesca, coletam minérios, encontram materiais
raros, melhoram suas ferramentas, desbloqueiam novas profundidades e descobrem
mistérios subterrâneos.

## Loop principal

1. **Descer** até a frente de mineração.
2. **Minerar** minérios com a picareta.
3. **Encher** a mochila até o limite de capacidade.
4. **Subir** e vender os minérios por moedas.
5. **Melhorar** picareta (mina mais rápido e minérios mais duros) ou mochila
   (carrega mais por viagem).
6. **Desbloquear** um bioma mais profundo, com minérios de maior valor.

O loop fecha em 60 a 120 segundos nas primeiras camadas. Cada volta precisa entregar
pelo menos uma recompensa visível: moedas, um minério novo, ou progresso de coleção.

## Biomas

A profundidade é a espinha dorsal da progressão. Cada bioma tem paleta própria,
iluminação própria e um conjunto de minérios.

| # | Bioma | Profundidade | Identidade visual |
| --- | --- | --- | --- |
| 1 | Entrada de Pedra | 0 a 50 m | Cinza e marrom, luz de lampião, madeira de escora |
| 2 | Cavernas de Cristal | 50 a 150 m | Azul e ciano, cristais emissivos |
| 3 | Veios de Magma | 150 a 300 m | Laranja e vermelho, rocha rachada brilhando |
| 4 | Gruta Fungal | 300 a 500 m | Verde e roxo, cogumelos bioluminescentes |
| 5 | Abismo Antigo | 500 m+ | Preto e dourado, ruínas e relíquias |

Fase 3 entrega apenas os biomas 1 e 2. Os demais são expansão.

## Minérios

Cada minério tem: dureza (quantos golpes aguenta), valor de venda, raridade e bioma
de origem. Minério mais profundo vale mais, mas exige picareta melhor.

Os seis primeiros, previstos para o MVP: Pedra, Carvão, Cobre, Ferro, Prata e
Cristal Azul. Valores em `ECONOMY.md`.

## Picaretas

Melhoram duas coisas: dano por golpe e velocidade de golpe. Uma picareta só consegue
quebrar minérios até certa dureza, então ela também funciona como chave de acesso ao
bioma seguinte.

## Mochilas

Definem quantos minérios cabem por viagem. É a melhoria que mais reduz tempo perdido
andando, então é a que o jogador sente mais cedo.

## Pets

Acompanham o jogador e dão bônus passivos: mais dano, mais velocidade, mais moedas
por venda ou chance de minério duplicado. Colecionáveis, com raridades. Expansão.

## Relíquias e coleções

Itens raros que não se vendem: completam coleções e dão bônus permanentes. Servem
para dar sentido a minerar depois que as moedas já não são o problema.

## Renascimento

Zera o progresso de moedas e ferramentas em troca de um multiplicador permanente.
É o que sustenta o jogo depois do fim do conteúdo linear.

## Eventos multiplayer

Momentos em que a mina muda para todos ao mesmo tempo: uma veia rara aparece, um
chefe de caverna surge, a mina treme. Objetivo é fazer os jogadores se juntarem.

## Interface

Precisa funcionar em PC, celular, tablet e console desde o começo. Elementos
mínimos: barra de capacidade da mochila, contador de moedas, feedback de dano no
minério, aviso de mochila cheia e menu de loja.

## Antipadrões a evitar

Mecânicas predatórias, recompensas enganosas e compras aleatórias pagas sem
verificar as regras aplicáveis do Roblox.
