import bpy,sys,math
from mathutils import Vector
n=sys.argv[1];bpy.ops.wm.open_mainfile(filepath=f'uit/{n}.blend');sc=bpy.context.scene;R=sc.render
for o in list(sc.objects):
    if o.type in('LIGHT','CAMERA'):bpy.data.objects.remove(o)
w=bpy.data.worlds.new('w');sc.world=w;w.use_nodes=True;w.node_tree.nodes['Background'].inputs[0].default_value=(.45,.65,1,1);w.node_tree.nodes['Background'].inputs[1].default_value=.7
l=bpy.data.lights.new('s','SUN');l.energy=4;l.angle=.03;o=bpy.data.objects.new('s',l);o.rotation_euler=(.75,.1,-.6);sc.collection.objects.link(o)
cm=bpy.data.cameras.new('c');cam=bpy.data.objects.new('c',cm);sc.collection.objects.link(cam);sc.camera=cam
R.engine='CYCLES';sc.cycles.samples=20;sc.cycles.use_denoising=True;sc.view_settings.view_transform='Standard'
def kijk(f,p,t,fov,w_,h):
    cam.location=p;cam.rotation_euler=(Vector(t)-Vector(p)).to_track_quat('-Z','Y').to_euler();cm.angle=fov;R.resolution_x=w_;R.resolution_y=h;R.filepath=f'/home/claude/squeaky/test/{f}.png';bpy.ops.render.render(write_still=True)
if n.startswith('huis'):
    for k in('dvacht','dkleed','darm1','darm2','dmond'):
        ob=sc.objects['Lift_'+k]
        if k[:4]=='darm':ob.hide_render=True
        ob.location=(1.55,-3,3.2) if k!='dmond' else (1.55,-3.425,3.22)
        ob.scale=(1.6,)*3
        if k=='dmond':ob.location=(1.55,-3.72,3.25)
    kijk(n,(5.2,-20,5.4),(5.2,0,5.7),.62,460,620)
elif n=='straat' or n.startswith('wereld'):kijk(n,(3,-20,4.5),(3,0,3.2),1.0,1200,560)
elif n=='bazen':
    O=lambda k:sc.objects['Lift_'+k]
    def kop(o,p,s=1):
        c=o.copy();sc.collection.objects.link(c);c.location=p;c.scale=(s,)*3
    for k in range(1,9):
        x,z=((k-1)%4)*3.9,-((k-1)//4)*4.3;O(f'm{k}').location=(x,0,z);kop(O('baron'),(x,.02,z+.52));kop(O('staart'),(x,.1,z+.52));kop(O('kern'),(x,-.84,z-.12))
        for t in(1,-1):
            kop(O('hand'),(x+t*.62,-.45,z+.74));bpy.ops.mesh.primitive_uv_sphere_add(location=(x+t*.185,-.32,z+.52+1.27),radius=.15);e=bpy.context.object;m=bpy.data.materials.new('w');m.use_nodes=True;m.node_tree.nodes['Principled BSDF'].inputs['Base Color'].default_value=(1,.95,.5,1);e.data.materials.append(m)
            bpy.ops.mesh.primitive_uv_sphere_add(location=(x+t*.175,-.44,z+.52+1.25),radius=.055);e=bpy.context.object;m=bpy.data.materials.new('w');m.use_nodes=True;m.node_tree.nodes['Principled BSDF'].inputs['Base Color'].default_value=(0,0,0,1);e.data.materials.append(m)
    for k in('baron','staart','hand','kern','deksel','mond','kluit'):O(k).hide_render=True
    kijk('bazen',(5.8,-26,-.6),(5.8,0,-1.5),.66,1500,900)
else:
    x=0
    for ob in [o for o in sc.objects if o.name.startswith('Lift_')]:ob.location=((x%9)*1.3,0,-(x//9)*1.3);x+=1
    kijk('dingen',(5.2,-15,-1.8),(5.2,0,-2.4),.75,1300,680)
