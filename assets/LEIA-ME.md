# Assets — MINA INFINITA

Padrões completos em `docs/ASSET_GUIDE.md`. Resumo do que importa na hora de usar:

## Escala

Tudo é modelado com **1 unidade do Blender = 1 stud**. A cena está com unit scale
0.01 e a exportação usa `Apply Scalings = FBX Unit Scale`, conforme a documentação
oficial da Roblox.

**Antes de usar qualquer modelo, importe `Models/Test_Escala_4studs.fbx` no Studio
e confirme que ele mede exatamente 4 x 4 x 4 studs.** Desmarque "Rescale if too
large" na importação. Se não der 4x4x4, avise: o pipeline inteiro depende disso e
eu corrijo antes de entregar mais arte.

## O que já existe

| Arquivo | Objetos | Tris | Observação |
| --- | --- | --- | --- |
| `Ores/Ore_Cobre_01.fbx` | Rocha + Veios | 200 | Minério do bioma 1, dureza 35 |
| `Ores/Ore_CristalAzul_01.fbx` | Rocha + Veios | 234 | Minério do bioma 2, dureza 160 |
| `Models/Pickaxe_Madeira_01.fbx` | Cabo + Cabeça | 80 | Picareta inicial, 4 studs |
| `Models/Test_Escala_4studs.fbx` | 1 cubo | 12 | Só para conferir escala |

Cada arquivo importa como um Model com MeshParts separados, um por cor. Dá para
trocar material e cor de cada parte no Studio sem mexer no modelo.

## Origem dos modelos

- Minério: origem na **base**, para assentar no chão da mina.
- Picareta: origem no **ponto de pega** do cabo, para encaixar na mão.

## Fontes

Os `.blend` ficam em `Blender/`, junto dos scripts que geraram tudo. Mudar a
proporção de um minério é mudar um número no script e rodar de novo.
