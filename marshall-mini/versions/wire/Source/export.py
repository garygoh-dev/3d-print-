"""Produce geometry-only millimetre 3MFs. Select the actual machine and material in the slicer."""
import lib3mf as l
import numpy as np
import trimesh as tm
from pathlib import Path
lib=l.get_wrapper()
jobs={'Wire-Fit.3mf':[('Gauge-01',118,128),('Gauge-02',138,128)],
      'Wire-01.3mf':[('Wire-01',128,128)],'Wire-02.3mf':[('Wire-02',128,128)]}
def create(file,parts):
    model=lib.CreateModel()
    for part,x,y in parts:
        m=tm.load(part+'.stl')
        assert m.is_volume and len(m.split(only_watertight=False))==1
        mesh=model.AddMeshObject()
        mesh.SetName(part)
        mesh.SetGeometry([l.Position(tuple(pt)) for pt in m.vertices],
                         [l.Triangle(tuple(f)) for f in m.faces])
        assert mesh.IsManifoldAndOriented() and mesh.IsValid()
        place=lib.GetIdentityTransform()
        place.Fields[3][0]=x
        place.Fields[3][1]=y
        model.AddBuildItem(mesh,place)
    writer=model.QueryWriter("3mf")
    writer.WriteToFile(str(file))
    checked=lib.CreateModel()
    reader=checked.QueryReader("3mf")
    reader.SetStrictModeActive(True)
    reader.ReadFromFile(str(file))
    assert reader.GetWarningCount()==0
    iterator=checked.GetMeshObjects()
    count=0
    while iterator.MoveNext():
        mo=iterator.GetCurrentMeshObject()
        print(file,mo.GetName(),mo.GetVertexCount(),mo.GetTriangleCount(),mo.IsValid(),mo.IsManifoldAndOriented())
        assert mo.IsValid() and mo.IsManifoldAndOriented()
        count+=1
    assert count==len(parts)
    r=tm.load(file,force='mesh')
    print('Re-imported',r.extents, r.bounds)
    assert r.is_volume and len(r.split())==count and abs(r.bounds[0,2])<.001
if __name__=='__main__':
    for file,items in jobs.items():
        create(file,items)
