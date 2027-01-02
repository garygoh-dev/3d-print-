import bpy, math, os, sys
from mathutils import Vector
from math import radians

args = sys.argv[sys.argv.index("--") + 1 :]
mode = args[0]
qual = int(args[1])
bpy.ops.wm.read_factory_settings(use_empty=True)
s = bpy.context.scene
s.render.engine = "CYCLES"
s.cycles.samples = qual
s.cycles.max_bounces = 3
s.cycles.diffuse_bounces = 1
s.cycles.glossy_bounces = 2
s.cycles.use_adaptive_sampling = True
s.cycles.adaptive_threshold = 0.04
s.cycles.use_denoising = False
s.render.resolution_x = 990
s.render.resolution_y = 598
s.render.resolution_percentage = 100
s.view_settings.view_transform = "AgX"
s.view_settings.look = "AgX - Medium High Contrast"
s.render.image_settings.file_format = "PNG"
s.render.filepath = os.path.abspath(mode + ".png")
s.world = bpy.data.worlds.new("Gallery")
s.world.use_nodes = True
s.world.node_tree.nodes["Background"].inputs[0].default_value = (0.62, 0.69, 0.78, 1)
s.world.node_tree.nodes["Background"].inputs[1].default_value = 0.42


def mat(name, color, rough, metal, texture=0.0):
    m = bpy.data.materials.new(name)
    m.diffuse_color = (*color, 1)
    m.use_nodes = True
    nd = m.node_tree.nodes
    link = m.node_tree.links.new
    sh = nd.get("Principled BSDF")
    sh.inputs["Base Color"].default_value = (*color, 1)
    sh.inputs["Roughness"].default_value = rough
    sh.inputs["Metallic"].default_value = metal
    if texture:
        tc = nd.new("ShaderNodeTexCoord")
        noise = nd.new("ShaderNodeTexNoise")
        noise.inputs["Scale"].default_value = 40
        noise.inputs["Detail"].default_value = 2.1
        link(tc.outputs["Object"], noise.inputs["Vector"])
        bump = nd.new("ShaderNodeBump")
        bump.inputs["Strength"].default_value = 0.26
        bump.inputs["Distance"].default_value = texture
        link(noise.outputs["Fac"], bump.inputs["Height"])
        link(bump.outputs["Normal"], sh.inputs["Normal"])
    return m


case = mat("Charcoal", (0.014, 0.014, 0.015), 0.43, 0.05, 0.0105)
face = mat("Charcoal grille", (0.021, 0.021, 0.022), 0.47, 0.04, 0.006)
jade = mat("Jade White", (0.88, 0.88, 0.85), 0.40, 0.0, 0.005)
ground = mat("Porcelain", (0.63, 0.588, 0.52), 0.74, 0.0, 0.0)


def addpart(part, mat, dist):
    bpy.ops.wm.stl_import(
        filepath=os.path.abspath("meshes/" + part + ".stl"), global_scale=0.1
    )
    ob = bpy.context.object
    ob.data.materials.append(mat)
    ob.rotation_euler = (math.pi / 2, 0, 0)
    ob.location = (0, dist, 0)
    bpy.ops.object.shade_smooth_by_angle(angle=radians(30), keep_sharp_edges=True)
    be = ob.modifiers.new("Edge highlights", "BEVEL")
    be.width = 0.009
    be.segments = 3
    be.harden_normals = True
    be.angle_limit = radians(36)
    be.use_clamp_overlap = True
    return ob


def aim(ob, point):
    ob.rotation_euler = (
        (Vector(point) - ob.location).to_track_quat("-Z", "Y").to_euler()
    )


def light(position, power, size, sizey, tint, target=(0, 0, 0.6)):
    data = bpy.data.lights.new("Softbox", type="AREA")
    data.energy = power
    data.shape = "RECTANGLE"
    data.size = size
    data.size_y = sizey
    data.color = tint
    ob = bpy.data.objects.new("Softbox", data)
    s.collection.objects.link(ob)
    ob.location = position
    aim(ob, target)


camdata = bpy.data.cameras.new("Lens")
cam = bpy.data.objects.new("Lens", camdata)
s.collection.objects.link(cam)
s.camera = cam
camdata.type = "ORTHO"
target = (0, -0.8, 0.04)
cam.location = (6, -24, 9.8)
camdata.ortho_scale = 10.94
if mode == "rear":
    cam.location = (-12.7, 21, 10.7)
    target = (0, -0.15, -0.09)
    camdata.ortho_scale = 11.7
if mode == "explode":
    cam.location = (-22, 18, 15)
    target = (0, 0, 0)
    camdata.ortho_scale = 16
    s.render.resolution_y = int(s.render.resolution_x * 0.78)
s.render.film_transparent = True
s.render.image_settings.color_mode = "RGBA"
if mode == "fit":
    cam.location = (10, -13, 15)
    target = (0, 0, 0.65)
    camdata.ortho_scale = 5.33
    for part, x in [("Gauge1", -1.1), ("Gauge2", 1.1)]:
        ob = addpart(part, face, 0)
        ob.rotation_euler = (0, 0, 0)
        ob.location = (x, 0, 0)
else:
    for k, m in [("Charcoal" + mode, case), ("Jade", jade)]:
        ob = addpart(k, m, 0)
        ob.rotation_euler = (math.pi / 2, 0, math.pi)
        ob.location = (0, -1.40, 0)
light((-4.85, -5.6, 8.4), 1050, 6, 7.0, (1, 0.94, 0.87))
light((3.5, 4.3, 6.5), 900, 8, 1.95, (0.87, 0.93, 1.0))
light((8.0, -4.6, 3.6), 580, 2.6, 6.2, (1, 0.96, 0.88))
light((-2, -6, 2), 150, 9, 2.7, (1, 0.97, 0.87))
aim(cam, target)
for dim in [512, 128]:
    s.render.filepath = os.path.abspath("thumb" + mode + "-" + str(dim) + ".png")
    s.render.resolution_x = s.render.resolution_y = dim
    bpy.ops.render.render(write_still=True)
