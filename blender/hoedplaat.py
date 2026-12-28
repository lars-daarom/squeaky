import bpy,math,sys
from mathutils import Vector
def rond(naam,bestand,kies,sch=1):
    bpy.ops.wm.open_mainfile(filepath=bestand);sc=bpy.context.scene;R=sc.render
    for o in list(sc.objects):
        if not kies(o):bpy.data.objects.remove(o)
    P=[o.matrix_world@Vector(c) for o in sc.objects for c in o.bound_box];lo=Vector([min(p[i] for p in P) for i in range(3)]);hi=Vector([max(p[i] for p in P) for i in range(3)]);c=(lo+hi)/2;s=max(hi.x-lo.x,hi.z-lo.z,.1)
    w=bpy.data.worlds.new('w');sc.world=w;w.use_nodes=True;w.node_tree.nodes['Background'].inputs[0].default_value=(.75,.88,1,1);w.node_tree.nodes['Background'].inputs[1].default_value=.75
    for e,rot,k in((3.6,(.7,.1,-.6),(1,.96,.9)),(1.2,(1.2,0,1.0),(.8,.92,1))):
        l=bpy.data.lights.new('s','SUN');l.energy=e;l.color=k;l.angle=.2;o=bpy.data.objects.new('s',l);o.rotation_euler=rot;sc.collection.objects.link(o)
    cm=bpy.data.cameras.new('c');cam=bpy.data.objects.new('c',cm);sc.collection.objects.link(cam);sc.camera=cam;cm.type='ORTHO';cm.ortho_scale=s*1.32;d=Vector((0,-6,1.5));cam.location=c+d;cam.rotation_euler=(-d).to_track_quat('-Z','Y').to_euler()
    R.engine='CYCLES';sc.cycles.samples=48;sc.cycles.use_denoising=True;sc.view_settings.view_transform='Standard';R.film_transparent=True;R.resolution_x=R.resolution_y=240;R.image_settings.color_mode='RGBA';R.filepath='/home/claude/squeaky/blender/ui/'+naam+'.png';bpy.ops.render.render(write_still=True)
D='/home/claude/squeaky/blender/uit/dingen.blend'
for h in('h_feest','h_boot','h_pot','h_kroon','h_eend','h_matroos','h_muts','h_fez','h_blad','h_koptel','h_antenne'):rond('hoed_'+h,D,lambda o:o.name=='Lift_'+h)
rond('eend',D,lambda o:o.name=='Lift_eend')
bpy.ops.wm.open_mainfile(filepath='/home/claude/bo/Bo.blend');print('NAMEN',[o.name for o in bpy.context.scene.objects])
rond('hoed_emmer','/home/claude/bo/Bo.blend',lambda o:'emmer' in o.name.lower() or 'hoed' in o.name.lower())
