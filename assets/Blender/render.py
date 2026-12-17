import bpy, sys, os, math
from mathutils import Vector

blend = sys.argv[sys.argv.index("--blend") + 1]
out   = sys.argv[sys.argv.index("--png") + 1]

bpy.ops.wm.open_mainfile(filepath=blend)
sc = bpy.context.scene

# enquadra tudo
objs = [o for o in sc.objects if o.type == 'MESH']
mins = Vector(( 1e9,  1e9,  1e9)); maxs = Vector((-1e9, -1e9, -1e9))
for o in objs:
    for c in o.bound_box:
        w = o.matrix_world @ Vector(c)
        for i in range(3):
            mins[i] = min(mins[i], w[i]); maxs[i] = max(maxs[i], w[i])
centro = (mins + maxs) / 2
tam = max((maxs - mins).x, (maxs - mins).y, (maxs - mins).z)

cam_d = bpy.data.cameras.new("Cam"); cam = bpy.data.objects.new("Cam", cam_d)
sc.collection.objects.link(cam); sc.camera = cam
dirv = Vector((1.0, -1.3, 0.75)).normalized()
cam.location = centro + dirv * (tam * 2.9)
r = (centro - cam.location).to_track_quat('-Z', 'Y')
cam.rotation_euler = r.to_euler()
cam_d.lens = 52

sc.render.engine = 'BLENDER_WORKBENCH'
sh = sc.display.shading
sh.light = 'STUDIO'
sh.color_type = 'MATERIAL'
sh.show_shadows = True
sh.show_cavity = True
sc.render.resolution_x = 460
sc.render.resolution_y = 460
sc.render.film_transparent = False
sc.world = bpy.data.worlds.new("W")
sc.world.color = (0.08, 0.09, 0.11)
sc.render.filepath = out
bpy.ops.render.render(write_still=True)
print("ok", out)
