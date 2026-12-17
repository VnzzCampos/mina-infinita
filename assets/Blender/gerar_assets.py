"""
MINA INFINITA - Geracao dos primeiros assets 3D
PC 1 - Arte

Padrao de escala: 1 unidade do Blender = 1 stud do Roblox.
Cena configurada com unit scale 0.01, conforme a documentacao oficial da Roblox.
Exportacao FBX com Apply Scalings = FBX Unit Scale.
"""
import bpy, bmesh, math, random, os, sys
from mathutils import Vector

OUT = sys.argv[sys.argv.index("--out") + 1] if "--out" in sys.argv else "/home/claude/work/out"
os.makedirs(OUT, exist_ok=True)
random.seed(7)

# ---------------------------------------------------------------- cena limpa
def limpar_cena():
    bpy.ops.wm.read_factory_settings(use_empty=True)
    sc = bpy.context.scene
    sc.unit_settings.system = 'METRIC'
    sc.unit_settings.scale_length = 0.01      # 1 unidade = 1 stud
    sc.unit_settings.length_unit = 'CENTIMETERS'
    return sc

def material(nome, cor, metalico=0.0, rugosidade=0.75):
    m = bpy.data.materials.new(nome)
    m.use_nodes = True
    bsdf = m.node_tree.nodes.get("Principled BSDF")
    bsdf.inputs["Base Color"].default_value = (*cor, 1.0)
    if "Metallic" in bsdf.inputs:
        bsdf.inputs["Metallic"].default_value = metalico
    if "Roughness" in bsdf.inputs:
        bsdf.inputs["Roughness"].default_value = rugosidade
    m.diffuse_color = (*cor, 1.0)
    return m

def aplicar(obj):
    """Aplica rotacao e escala - obrigatorio antes de exportar para Roblox."""
    bpy.ops.object.select_all(action='DESELECT')
    obj.select_set(True)
    bpy.context.view_layer.objects.active = obj
    bpy.ops.object.transform_apply(location=False, rotation=True, scale=True)

def plano(obj):
    bpy.ops.object.select_all(action='DESELECT')
    obj.select_set(True)
    bpy.context.view_layer.objects.active = obj
    bpy.ops.object.shade_flat()

def tris(obj):
    m = obj.data
    return sum(len(p.vertices) - 2 for p in m.polygons)

# ---------------------------------------------------------------- cubo teste
def cubo_teste():
    limpar_cena()
    bpy.ops.mesh.primitive_cube_add(size=4.0, location=(0, 0, 2.0))
    c = bpy.context.active_object
    c.name = "Test_Escala_4studs"
    c.data.materials.append(material("M_Teste", (0.9, 0.2, 0.2)))
    aplicar(c)
    return c

# ---------------------------------------------------------------- minerio
def minerio(nome, cor_rocha, cor_veio, raio=1.3, n_veios=6):
    """Rocha low poly facetada com veios de minerio incrustados."""
    limpar_cena()

    bpy.ops.mesh.primitive_ico_sphere_add(subdivisions=2, radius=raio, location=(0, 0, 0))
    rocha = bpy.context.active_object
    rocha.name = nome + "_Rocha"

    # deforma os vertices para quebrar a esfera e virar pedra
    me = rocha.data
    bm = bmesh.new(); bm.from_mesh(me)
    for v in bm.verts:
        d = v.co.normalized()
        f = 1.0 + random.uniform(-0.26, 0.20)
        v.co = d * (raio * f)
        v.co.z *= 0.82                      # achata um pouco
    # achata a base para assentar no chao
    menor = min(v.co.z for v in bm.verts)
    for v in bm.verts:
        if v.co.z < menor * 0.55:
            v.co.z = menor * 0.55
    bm.to_mesh(me); bm.free()

    # origem na base: o minerio e posicionado pelo chao no jogo
    desloca = -min((rocha.matrix_world @ v.co).z for v in rocha.data.vertices)
    for v in rocha.data.vertices:
        v.co.z += desloca

    rocha.data.materials.append(material("M_" + nome + "_Rocha", cor_rocha))
    plano(rocha); aplicar(rocha)

    # veios: octaedros pequenos na superficie
    veios = []
    for i in range(n_veios):
        theta = random.uniform(0, math.tau)
        phi = random.uniform(0.35, 2.0)
        d = Vector((math.sin(phi) * math.cos(theta),
                    math.sin(phi) * math.sin(theta),
                    math.cos(phi))).normalized()
        pos = d * (raio * 0.80)
        pos.z = pos.z * 0.82 + desloca
        s = random.uniform(0.17, 0.30)
        bpy.ops.mesh.primitive_ico_sphere_add(subdivisions=1, radius=s, location=pos)
        v = bpy.context.active_object
        v.name = f"{nome}_Veio_{i:02d}"
        v.rotation_euler = (random.uniform(0, 3.14),) * 3
        v.scale = (1.0, 1.0, random.uniform(0.6, 1.1))
        plano(v); aplicar(v)
        veios.append(v)

    # junta os veios num objeto so (1 material)
    bpy.ops.object.select_all(action='DESELECT')
    for v in veios:
        v.select_set(True)
    bpy.context.view_layer.objects.active = veios[0]
    bpy.ops.object.join()
    bloco = bpy.context.active_object
    bloco.name = nome + "_Veios"
    bloco.data.materials.clear()
    bloco.data.materials.append(material("M_" + nome + "_Veio", cor_veio, metalico=0.6, rugosidade=0.35))
    aplicar(bloco)

    return rocha, bloco

# ---------------------------------------------------------------- picareta
def picareta(nome, cor_cabo, cor_cabeca):
    """Picareta de 4 studs, origem no ponto onde a mao segura."""
    limpar_cena()

    # cabo: 4 studs de comprimento no eixo Y
    bpy.ops.mesh.primitive_cylinder_add(vertices=8, radius=0.13, depth=4.0, location=(0, 0, 0))
    cabo = bpy.context.active_object
    cabo.name = nome + "_Cabo"
    cabo.rotation_euler = (math.radians(90), 0, 0)
    cabo.data.materials.append(material("M_" + nome + "_Cabo", cor_cabo, rugosidade=0.85))
    plano(cabo); aplicar(cabo)

    # cabeca: cubo esticado e afunilado nas duas pontas
    bpy.ops.mesh.primitive_cube_add(size=1.0, location=(0, 2.0, 0))
    cab = bpy.context.active_object
    cab.name = nome + "_Cabeca"
    cab.scale = (1.55, 0.26, 0.34)
    aplicar(cab)

    me = cab.data
    bm = bmesh.new(); bm.from_mesh(me)
    for v in bm.verts:
        if abs(v.co.x) > 1.0:               # pontas
            v.co.y *= 0.30
            v.co.z *= 0.42
            v.co.x *= 1.22
        # inclina as pontas para frente, formato de bico
        v.co.y += (abs(v.co.x) ** 1.6) * 0.16
    bm.to_mesh(me); bm.free()

    cab.data.materials.append(material("M_" + nome + "_Cabeca", cor_cabeca, metalico=0.25, rugosidade=0.5))
    plano(cab); aplicar(cab)

    # origem no ponto de pega: 1.3 stud abaixo do centro do cabo
    for o in (cabo, cab):
        for v in o.data.vertices:
            v.co.y -= -1.3

    return cabo, cab

# ---------------------------------------------------------------- exportacao
def exportar(caminho_fbx, caminho_blend):
    bpy.ops.object.select_all(action='SELECT')
    bpy.ops.export_scene.fbx(
        filepath=caminho_fbx,
        use_selection=True,
        global_scale=1.0,
        apply_scale_options='FBX_SCALE_UNITS',   # "FBX Unit Scale" da doc da Roblox
        apply_unit_scale=True,
        axis_forward='-Z',
        axis_up='Y',
        object_types={'MESH'},
        mesh_smooth_type='FACE',
        use_mesh_modifiers=True,
        add_leaf_bones=False,
        bake_space_transform=False,
        path_mode='COPY',
        embed_textures=True,
    )
    bpy.ops.wm.save_as_mainfile(filepath=caminho_blend)

# ---------------------------------------------------------------- execucao
relatorio = []

c = cubo_teste()
exportar(f"{OUT}/Test_Escala_4studs.fbx", f"{OUT}/Test_Escala_4studs.blend")
relatorio.append(("Test_Escala_4studs", tris(c), "4 x 4 x 4 studs exatos"))

r, v = minerio("Ore_Cobre_01", (0.33, 0.30, 0.28), (0.78, 0.37, 0.14))
exportar(f"{OUT}/Ore_Cobre_01.fbx", f"{OUT}/Ore_Cobre_01.blend")
relatorio.append(("Ore_Cobre_01", tris(r) + tris(v), "rocha + veios de cobre"))

r2, v2 = minerio("Ore_CristalAzul_01", (0.22, 0.25, 0.34), (0.25, 0.70, 0.95), raio=1.45, n_veios=7)
exportar(f"{OUT}/Ore_CristalAzul_01.fbx", f"{OUT}/Ore_CristalAzul_01.blend")
relatorio.append(("Ore_CristalAzul_01", tris(r2) + tris(v2), "rocha + cristais azuis"))

a, b = picareta("Pickaxe_Madeira_01", (0.46, 0.30, 0.17), (0.55, 0.56, 0.58))
exportar(f"{OUT}/Pickaxe_Madeira_01.fbx", f"{OUT}/Pickaxe_Madeira_01.blend")
relatorio.append(("Pickaxe_Madeira_01", tris(a) + tris(b), "cabo + cabeca, 4 studs"))

print("\n=== RELATORIO DE GERACAO ===")
for nome, t, obs in relatorio:
    print(f"{nome:28s} {t:5d} tris   {obs}")
print("\nArquivos em:", OUT)
for f in sorted(os.listdir(OUT)):
    print("  ", f, os.path.getsize(os.path.join(OUT, f)), "bytes")
