import argparse
import math
import sys
from pathlib import Path

import bpy
from mathutils import Vector

args = argparse.ArgumentParser()
args.add_argument("--out", type=Path, required=True)
options = args.parse_args(sys.argv[sys.argv.index("--") + 1:] if "--" in sys.argv else [])
options.out.mkdir(parents=True, exist_ok=True)

bpy.ops.object.select_all(action="SELECT")
bpy.ops.object.delete(use_global=False)
scene = bpy.context.scene

def material(name, color):
    mat = bpy.data.materials.new(name)
    mat.diffuse_color = (*color, 1)
    return mat

floor = material("Concrete floor", (0.24, 0.29, 0.34))
wall = material("Blue gray concrete", (0.39, 0.45, 0.49))
steel = material("Dark steel", (0.09, 0.13, 0.17))
amber = material("Safety amber", (1.0, 0.50, 0.05))
lime = material("Containment green", (0.45, 0.87, 0.10))
avatar = material("Scale marker", (0.91, 0.83, 0.70))

def box(name, center, size, surface, bevel=0):
    bpy.ops.mesh.primitive_cube_add(size=1, location=center)
    obj = bpy.context.object
    obj.name = name
    obj.dimensions = size
    bpy.ops.object.transform_apply(location=False, rotation=False, scale=True)
    obj.data.materials.append(surface)
    if bevel:
        edge = obj.modifiers.new("Edge highlight", "BEVEL")
        edge.width = bevel
        edge.segments = 1
        normals = obj.modifiers.new("Face normals", "WEIGHTED_NORMAL")
        normals.keep_sharp = True
    return obj

def cylinder(name, center, radius, depth, surface, vertices=16):
    bpy.ops.mesh.primitive_cylinder_add(vertices=vertices, radius=radius, depth=depth, location=center)
    obj = bpy.context.object
    obj.name = name
    obj.data.materials.append(surface)
    return obj

def ring_mesh(name, x, y, rings, surface, sides=16):
    verts = [(x + radius * math.cos(2 * math.pi * j / sides),
              y + radius * math.sin(2 * math.pi * j / sides), z)
             for z, radius in rings for j in range(sides)]
    faces = [tuple(reversed(range(sides)))]
    for k in range(len(rings)-1):
        for j in range(sides):
            a, b = k*sides + j, k*sides + (j+1)%sides
            faces.append((a,b,b+sides,a+sides))
    faces.append(tuple(range((len(rings)-1)*sides,len(rings)*sides)))
    mesh = bpy.data.meshes.new(name)
    mesh.from_pydata(verts, [], faces)
    mesh.update()
    obj = bpy.data.objects.new(name, mesh)
    scene.collection.objects.link(obj)
    obj.data.materials.append(surface)
    return obj

# One Blender unit is one blockout unit. Recheck import scale against the target rig.
box("Zone floor", (0, 18, -0.4), (30, 52, 0.8), floor)
for side in (-1, 1):
    box("Retaining wall", (side*14.7, 18, 2), (0.6, 52, 4), wall)
    box("Route stripe", (side*6, 11, 0.012), (0.22, 35, 0.024), amber)
    for y in (1, 9, 17):
        box("Rail post", (side*7, y, 0.85), (0.4, 0.4, 1.7), steel, 0.05)
    box("Rail cap", (side*7, 9, 1.55), (0.32, 17, 0.18), amber)
box("Approach marker", (0, -4, 0.025), (12, 0.5, 0.05), lime)
for x in (-8.1, 8.1):
    box("Checkpoint pier", (x, 1, 3.2), (1.3, 2, 6.4), steel, 0.12)
    box("Checkpoint light", (x, -0.03, 4.25), (0.67, 0.18, 2.35), lime, 0.04)
box("Checkpoint span", (0, 1, 6.35), (17.5, 1.2, 0.85), steel, 0.12)

for x,y,h in ((-8.5,35,17),(7.9,39,19)):
    ring_mesh("Cooling tower", x,y,[(0,5),(3,4.3),(8,3.1),(h-3,3.15),(h,4.1)],wall)
    ring_mesh("Tower crown", x,y,[(h-0.4,4.1),(h+0.12,4.2)],steel)
    ring_mesh("Safety collar", x,y,[(2,4.7),(2.5,4.6)],amber)

for x,y in ((-4.2,12),(4.2,17),(-4.2,24)):
    cylinder("Plinth", (x,y,0.36), 1.42, 0.72, steel)
    cylinder("Plinth trim", (x,y,0.69), 1.28, 0.14, amber)
    ring_mesh("Containment shell",x,y,[(0.75,0.69),(1.1,1.04),(2.05,1.03),(2.8,0.62),(3.12,0.18)],wall)
    ring_mesh("Shell seam",x,y,[(1.55,1.067),(1.70,1.067)],lime)

# Original guard proxy. Body masses and contact points are the focus of this model.
for x in (-2.4,2.4):
    box("Guardian foot", (x, 30.0, 0.45), (1.6, 2.55, 0.9), steel, 0.20)
    box("Guardian leg", (x, 30.7, 1.7), (0.95, 0.95, 2.6), wall, 0.12)
box("Guardian chest", (0, 30.3, 3.0), (5.9, 3.2, 2.8), steel, 0.45)
box("Guardian visor", (0, 28.56, 3.2), (3.1, 0.32, 0.53), lime, 0.10)
for x in (-3.1,3.1):
    box("Guardian shoulder", (x, 30.35, 3.38), (1.4, 2.1, 1.3), amber, 0.22)
box("Rig torso marker", (0,-0.5,2.15), (1.1,0.65,1.35), avatar, 0.08)
box("Rig head marker", (0,-0.5,3.22), (0.79,0.72,0.77), avatar, 0.08)
for x in (-0.29,0.29):
    box("Rig leg marker", (x,-0.5,0.73), (0.45,0.58,1.46), avatar, 0.04)

bpy.ops.object.camera_add(location=(7,-30,13))
cam = bpy.context.object
cam.rotation_euler = (Vector((0,17,7.0))-cam.location).to_track_quat("-Z","Y").to_euler()
cam.data.lens = 32
scene.camera = cam
scene.render.engine = "BLENDER_WORKBENCH"
scene.display.shading.light = "STUDIO"
scene.display.shading.color_type = "MATERIAL"
scene.display.shading.show_cavity = True
scene.display.shading.cavity_type = "BOTH"
scene.display.shading.background_type = "WORLD"
scene.world.color = (0.11,0.15,0.20)
scene.render.resolution_x,scene.render.resolution_y = 960,540
scene.render.resolution_percentage = 100
scene.render.image_settings.file_format = "PNG"
scene.render.filepath = str(options.out / "Nuclear blockout.png")
bpy.ops.wm.save_as_mainfile(filepath=str(options.out / "nuclear_blockout.blend"))
bpy.ops.render.render(write_still=True)
cam.location = (7,2.7,6.5)
cam.rotation_euler = (Vector((0,27,7))-cam.location).to_track_quat("-Z","Y").to_euler()
cam.data.lens = 25
scene.render.filepath = str(options.out / "Nuclear encounter.png")
bpy.ops.render.render(write_still=True)
print("BLOCKOUT_OK", len([o for o in scene.objects if o.type == "MESH"]))
