# ASSET GUIDE — Padrões de arte da MINA INFINITA

Responsável: PC 3 — Designer.
Este documento é obrigatório para qualquer pessoa que criar ou importar arte.

## 1. Escala: Blender para Roblox

Esse é o erro que mais quebra projeto iniciante. O padrão do projeto:

- **Modele com 1 unidade do Blender = 1 stud.** Um quadrado da grade é um stud.
- **Exporte em `.fbx`** com `Transform > Scale = 0.01` e
  `Apply Scalings = FBX Unit Scale`.
- Na seção `Armature`, desative `Add Leaf Bones`.
- Na importação do Roblox Studio, **desmarque "Rescale if too large"**.

Referências de proporção, para não modelar nada fora de escala:

| Objeto | Tamanho alvo |
| --- | --- |
| Avatar do Roblox | cerca de 5 studs de altura |
| Minério pequeno (nódulo) | 2 a 3 studs |
| Minério grande (veio) | 4 a 6 studs |
| Picareta | 4 studs de comprimento |
| Rocha de cenário | 3 a 12 studs |
| Pet | 2 a 3 studs |

Observação técnica: a física do Roblox usa 1 stud = 0,28 m. Não modele em metros
reais — modele em studs, como acima.

## 2. Antes de exportar, sempre

1. `Ctrl+A` → Rotation & Scale. Sem isso o modelo chega torto ou com tamanho errado.
2. Origem no ponto que faz sentido para o jogo: minério na base, picareta no cabo
   onde a mão segura.
3. Objeto apontando para o eixo correto, conferido no Studio, não só no Blender.
4. Sem modificadores pendentes que você não queira aplicar.
5. Sem objetos escondidos sobrando na cena.

## 3. Orçamento de polígonos

Estilo do jogo: **low poly stylized**. Formas legíveis, silhueta forte, pouca
geometria. O jogo roda em celular, então geometria barata não é opcional.

| Tipo de asset | Triângulos alvo | Máximo |
| --- | --- | --- |
| Minério | 150 a 400 | 600 |
| Rocha de cenário | 100 a 300 | 500 |
| Picareta | 300 a 600 | 900 |
| Mochila | 400 a 800 | 1.200 |
| Pet | 600 a 1.500 | 2.500 |
| Peça de cenário grande | 500 a 1.500 | 2.500 |

Se um asset estourar o máximo, simplifique a malha — não aumente o orçamento.

## 4. Materiais e cor

- **Uma cor sólida por face, sem textura**, sempre que possível. O estilo do jogo
  depende de cor chapada e silhueta, não de detalhe de textura.
- **1 material por objeto.** Um asset pode ter 2 ou 3 objetos quando precisar de
  cores diferentes: o minério é `_Rocha` + `_Veios`, a picareta é `_Cabo` +
  `_Cabeca`. Cada objeto vira um MeshPart de cor sólida no Roblox, e o PC 2 pode
  trocar material e cor de cada parte sem mexer no modelo.
- Minério raro pode ter parte emissiva, feita no Studio com `Neon`, não no Blender.
- Não use textura de 4K. Se precisar de textura, 512 px resolve quase tudo aqui.

### Paleta por bioma

| Bioma | Cores base |
| --- | --- |
| Entrada de Pedra | cinza frio, marrom madeira, bege |
| Cavernas de Cristal | azul profundo, ciano, branco gelo |
| Veios de Magma | laranja, vermelho escuro, preto basalto |
| Gruta Fungal | verde musgo, roxo, rosa bioluminescente |
| Abismo Antigo | preto, dourado, âmbar |

A cor do minério precisa ser distinguível **à distância e no escuro**. Se dois
minérios do mesmo bioma ficarem parecidos na tela pequena, um dos dois muda.

## 5. Nomenclatura

Sem acento, sem espaço, sem caractere especial. O Roblox e o Git tratam mal os três.

```
Ore_Cobre_01.blend
Ore_Cobre_01.fbx
Pickaxe_Ferro_01.fbx
Backpack_Couro_01.fbx
Pet_MorcegoCristal_01.fbx
Env_Rocha_Grande_03.fbx
UI_Icone_Moeda.png
```

Padrão: `Categoria_Nome_Variante`. Categorias: `Ore`, `Pickaxe`, `Backpack`, `Pet`,
`Env`, `UI`.

## 6. Onde cada arquivo fica

```
assets/Blender/       arquivos .blend de trabalho (a fonte)
assets/Ores/          minérios exportados
assets/Models/        picaretas, mochilas e objetos gerais
assets/Pets/          pets
assets/Environment/   rochas, estruturas e peças de cenário
assets/UI/            ícones e elementos de interface
```

O `.blend` é a fonte e **sempre** vai junto do arquivo exportado. Sem o `.blend`
ninguém consegue corrigir o modelo depois.

## 7. Depois de importar no Studio: aplicar a paleta

**O importador de FBX do Roblox não traz as cores do Blender.** Toda MeshPart
chega branca. Isso é esperado, não é erro de modelagem.

Por isso cada asset é exportado com **uma MeshPart por cor**, e a cor real é
aplicada no Studio pelo script `assets/aplicar-paleta.luau`. Cole ele na barra de
comandos do Studio depois de importar: ele aplica cor, material e solda as peças
do modelo, e define a PrimaryPart.

Outra consequência do import: as peças vêm **soltas**, sem solda. Sem isso o
modelo se desmonta ao primeiro movimento. O script resolve os dois de uma vez.

Evite o material `Metal` do Roblox em peças grandes: ele reflete o céu inteiro e
destrói a leitura low poly. Use `SmoothPlastic` com `Reflectance` baixa, `Slate`
para rocha e `Neon` só nos cristais.

## 8. Como os assets são gerados

Os modelos são feitos por script Python no Blender, não à mão. Os scripts ficam em
`assets/Blender/`:

- `gerar_assets.py` — minérios e o cubo de teste de escala
- `gerar_v3.py` — picareta
- `render.py` — gera a imagem de preview de um `.blend`

Rodar: `blender --background --python assets/Blender/gerar_assets.py -- --out PASTA`

Vantagem: mudar a proporção de um minério é mudar um número e rodar de novo, em vez
de remodelar. Os `.blend` continuam sendo salvos e podem ser editados à mão
normalmente.

## 9. Checklist de entrega de um asset

Um asset só está pronto quando todos estes itens estão verdadeiros:

- [ ] Está dentro do orçamento de triângulos
- [ ] Tem 1 material só
- [ ] Rotação e escala aplicadas
- [ ] Origem no ponto certo
- [ ] Nome no padrão, sem acento nem espaço
- [ ] `.blend` e `.fbx` salvos na pasta correta
- [ ] Importado no Roblox Studio, com a paleta aplicada, e conferido na escala certa
- [ ] Nome da peça incluído em `assets/aplicar-paleta.luau`
- [ ] Registrado em `docs/CHANGELOG.md`

Não marque um asset como concluído sem ter visto ele dentro do Roblox Studio.
