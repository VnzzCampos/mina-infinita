import bpy, bmesh, math, os, sys
from mathutils import Vector
OUT = sys.argv[sys.argv.index("--out") + 1]

def limpar():
    bpy.ops.wm.read_factory_settings(use_empty=True)
    s = bpy.context.scene
    s.unit_settings.system='METRIC'; s.unit_settings.scale_length=0.01
    s.unit_settings.length_unit='CENTIMETERS'

def mat(n,c,met=0.0,rug=0.75):
    m=bpy.data.materials.new(n); m.use_nodes=True
    b=m.node_tree.nodes.get("Principled BSDF")
    b.inputs["Base Color"].default_value=(*c,1.0)
    b.inputs["Metallic"].default_value=met; b.inputs["Roughness"].default_value=rug
    m.diffuse_color=(*c,1.0); return m

def malha(nome, verts, faces):
    me=bpy.data.meshes.new(nome); me.from_pydata([tuple(v) for v in verts],[],faces)
    me.validate(); me.update()
    o=bpy.data.objects.new(nome,me); bpy.context.scene.collection.objects.link(o)
    for p in o.data.polygons: p.use_smooth=False
    return o

def tris(o): return sum(len(p.vertices)-2 for p in o.data.polygons)

limpar()
# ---- geometria em coordenadas de mundo, origem no ponto de pega ----
# cabo: eixo Y, de -1.30 (base) a +2.60 (topo). Comprimento 3.9 studs.
Y0, Y1 = -1.30, 2.60
LADOS = 8
verts, faces = [], []
for k, y in enumerate((Y0, Y1)):
    t = k
    r = 0.115 + 0.045 * t          # afunila para baixo
    for i in range(LADOS):
        a = math.tau * i / LADOS
        verts.append(Vector((math.cos(a)*r, y, math.sin(a)*r)))
for i in range(LADOS):
    j = (i+1) % LADOS
    faces.append([i, j, LADOS+j, LADOS+i])
faces.append(list(range(LADOS-1, -1, -1)))
faces.append(list(range(LADOS, 2*LADOS)))
cabo = malha("Pickaxe_Madeira_01_Cabo", verts, faces)
cabo.data.materials.append(mat("M_Pickaxe_Madeira_01_Cabo",(0.46,0.30,0.17),rug=0.88))

# cabeca: secoes ao longo de X, centradas no topo do cabo
YC = 2.25
secoes = [
    (-1.80, 0.030, 0.040),
    (-1.20, 0.095, 0.150),
    (-0.55, 0.165, 0.270),
    ( 0.00, 0.200, 0.330),
    ( 0.55, 0.165, 0.270),
    ( 1.20, 0.090, 0.235),
    ( 1.85, 0.035, 0.300),
]
verts, faces = [], []
for x, hy, hz in secoes:
    dy = -(abs(x)**1.75) * 0.20
    dz = -(abs(x)**2.1) * 0.055
    b = len(verts)
    verts += [Vector((x, YC+dy-hy, dz-hz)), Vector((x, YC+dy+hy, dz-hz)),
              Vector((x, YC+dy+hy, dz+hz)), Vector((x, YC+dy-hy, dz+hz))]
    if b:
        a = b-4
        for i in range(4):
            j=(i+1)%4; faces.append([a+i, a+j, b+j, b+i])
n=len(verts)
faces.append([0,3,2,1]); faces.append([n-4,n-3,n-2,n-1])
cab = malha("Pickaxe_Madeira_01_Cabeca", verts, faces)
cab.data.materials.append(mat("M_Pickaxe_Madeira_01_Cabeca",(0.56,0.57,0.59),met=0.35,rug=0.45))

bpy.ops.object.select_all(action='SELECT')
bpy.ops.export_scene.fbx(filepath=f"{OUT}/Pickaxe_Madeira_01.fbx", use_selection=True,
    global_scale=1.0, apply_scale_options='FBX_SCALE_UNITS', apply_unit_scale=True,
    axis_forward='-Z', axis_up='Y', object_types={'MESH'}, mesh_smooth_type='FACE',
    add_leaf_bones=False, bake_space_transform=False, path_mode='COPY', embed_textures=True)
bpy.ops.wm.save_as_mainfile(filepath=f"{OUT}/Pickaxe_Madeira_01.blend")
print(f"PICARETA {tris(cabo)+tris(cab)} tris  cabo Y[{Y0},{Y1}]  cabeca em Y={YC}")
