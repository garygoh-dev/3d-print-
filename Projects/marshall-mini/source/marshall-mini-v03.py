"""Build the vented V3 from the existing V2 PLA 05 project. Use Python 3.12,
manifold3d 4.0.0, numpy 2.6.0 and trimesh 5.2.6. Run with the old 3MF and a
new output path as arguments. The output is a project to slice in Bambu Studio.
Dimensions are in mm, looking into the rear with the knobs at the top.
"""
import argparse
import json
from pathlib import Path
import re
import xml.etree.ElementTree as ET
import zipfile

import manifold3d as md
import numpy as np
import trimesh as tm

# Preserve the seats, spring slots and catch roots between the three openings.
BAYS = [(-28.10, -23.45), (-8.85, 7.80), (22.40, 28.10)]
FACE = 2.32
FLOOR = 4.80
SEAT = 10.88
MODEL = '3D/Objects/object_1.model'
SETTINGS = 'Metadata/model_settings.config'
PROFILE = 'Metadata/project_settings.config'
M = md.Manifold


def box(x0, x1, y0, y1, z0, z1):
    return M.cube((x1-x0, y1-y0, z1-z0)).translate((x0, y0, z0))


def mesh_data(xml, idx):
    obj = ET.fromstring(xml).find(f'.//{{*}}object[@id="{idx}"]')
    vertices = np.array([[float(v.get(k)) for k in 'xyz']
                         for v in obj.findall('.//{*}vertex')])
    faces = np.array([[int(v.get(k)) for k in ('v1','v2','v3')]
                      for v in obj.findall('.//{*}triangle')], dtype='u4')
    return vertices, faces


def body(xml):
    vertices, faces = mesh_data(xml, 1)
    points = vertices * [-1, 1, -1] + [0, -.8, 7.52]
    part = M(md.Mesh(np.round(points, 5).astype('f4'), faces))
    assert part.status() == md.Error.NoError
    return part


def openings(part):
    # Follow the existing grille outlines. Never cut across the inlay or border.
    for poly in part.slice(.51).to_polygons():
        x0, y0 = poly.min(axis=0)
        x1, y1 = poly.max(axis=0)
        if abs(x1-x0-2.16) > .001 or abs(y1-y0-1.36) > .001:
            continue
        if y0 < -9.35 or y1 > 9.35:
            continue
        if any(a+.45 <= x0 and x1 <= b-.45 for a,b in BAYS):
            yield md.CrossSection([poly[::-1].copy()])


def cradle(old):
    holes = list(openings(old))
    removed = [box(a,b,-9.41,9.41,FACE,SEAT+.1) for a,b in BAYS]
    # Start at the 1 mm floor of each original blind recess.
    removed.extend(M.extrude(p, FACE-.98).translate((0,0,1)) for p in holes)
    part = M.batch_boolean([old, *removed], md.OpType.Subtract).simplify(.00005)
    assert part.status() == md.Error.NoError
    assert len(part.decompose()) == 1
    print('Extra grille ports', len(holes), 'area mm2', sum(p.area() for p in holes))
    print('CAD volume reduction mm3',old.volume()-part.volume())
    # Preserve both clip stations.
    for x in (-16.15,15.10):
        zone = box(x-7.2,x+7.2,-15,15,0,16)
        assert abs((old ^ zone).volume()-(part ^ zone).volume()) < .005
    # Estimated V2 fit envelopes. The rectangular grid proxy has a small
    # overlap with the snug hook ramps. Compare it with the unchanged V2.
    assert len(holes) == 31
    for hole in holes:
        x0,y0,x1,y1 = hole.bounds()
        x,y = (x0+x1)/2, (y0+y1)/2
        assert (part ^ box(x-.4,x+.4,y-.4,y+.4,-.2,FLOOR)).volume() < .0001
    for block in [box(-28.9,32.9,-6.1,6.1,5.28,10.88),
                  box(-33.7,36.3,-8.9,8.9,10.881,11.211),
                  box(-38,38,-9,9,11.24,13.19)]:
        print('Fixture interference mm3', (part ^ block).volume())
        assert (part ^ block).volume() <= (old ^ block).volume()+.001
    for a,b in BAYS:
        passage = box(a+.02,b-.02,-14.5,14.5,FACE+.02,FLOOR-.02)
        assert (part ^ passage).volume() < .001
        assert any(a < p.bounds()[0] < b for p in holes)
        for y in (-12.3,12.3):
            inlet = box(a+.05,b-.05,y-.45,y+.45,2.4,16)
            assert (part ^ inlet).volume() < .001
    return part


def encode(part):
    m = part.to_mesh()
    v = m.vert_properties[:,:3].astype(float)
    f = m.tri_verts
    t = tm.Trimesh(vertices=v,faces=f)
    assert t.is_volume and len(t.split(only_watertight=False)) == 1
    assert np.allclose(t.extents,[90,41.60,15.04],atol=.0001)
    local = v*[-1,1,-1]+[0,.8,7.52]
    vertices = ''.join('<vertex x="%.7f" y="%.7f" z="%.7f"/>' % tuple(p) for p in local)
    triangles = ''.join('<triangle v1="%d" v2="%d" v3="%d"/>' % tuple(p) for p in f)
    xml = f'<mesh><vertices>{vertices}</vertices><triangles>{triangles}</triangles></mesh>'
    return xml.encode(), len(f)


def build(source, dest):
    with zipfile.ZipFile(source) as z:
        files = {n:z.read(n) for n in z.namelist()
                 if not n.startswith(('Metadata/plate_1.', 'Metadata/_rels/',
                                      'Metadata/slice_info.', 'Metadata/filament_sequence.'))
                 or n.endswith('.png')}
    src = files[MODEL]
    files['3D/3dmodel.model'] = files['3D/3dmodel.model'].replace(b'2027-01-02', b'2027-01-03')
    xml, count = encode(cradle(body(src)))
    files[MODEL] = re.sub(rb'<mesh>.*?</mesh>',xml,src,count=1,flags=re.S)
    # Keep clearance around all four clips while supporting the short seat pads.
    for idx in (3,4):
        def shrink(match):
            return match[1] + re.sub(rb'x="(-?)6[.]3[0-9]*"',rb'x="\g<1>5.75"',match[2])
        files[MODEL] = re.sub(rb'(<object id="%d"[^>]*>)(.*?</object>)'%idx,
                              shrink,files[MODEL],flags=re.S)
        assert abs(np.ptp(mesh_data(files[MODEL],idx)[0][:,0])-11.5)<.001
    meta = ET.fromstring(files[SETTINGS])
    meta.find('object/metadata[@face_count]').set('face_count',str(count+4380))
    meta.find('object/part/mesh_stat').set('face_count',str(count))
    meta.find('object/metadata[@key="name"]').set('value','Marshall MINI V3 vented')
    meta.find('object/part/metadata[@key="name"]').set('value','V3 vented cradle')
    meta.find('object/part/metadata[@key="source_file"]').set('value','marshall-mini-v03.stl')
    plate = meta.find('plate')
    plate.find('metadata[@key="plater_name"]').set('value','Marshall V3 - PLA 06 grille up')
    plate.remove(plate.find('metadata[@key="gcode_file"]'))
    files[SETTINGS] = ET.tostring(meta,encoding='utf-8',xml_declaration=True)
    profile = json.loads(files[PROFILE])
    # Bambu Studio 02.09.02.65 serializes Rectilinear as "zig-zag".
    profile['sparse_infill_pattern'] = 'zig-zag'
    profile['support_object_first_layer_gap'] = '2.6'
    keys = profile['different_settings_to_system']
    keys[0] = ';'.join(sorted(set(keys[0].split(';')) | {'sparse_infill_pattern'}))
    files[PROFILE] = json.dumps(profile,indent=4).encode()
    with zipfile.ZipFile(dest,'x',compression=zipfile.ZIP_DEFLATED) as z:
        for name,data in files.items():
            z.writestr(name,data)


if __name__=='__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('source',type=Path)
    parser.add_argument('dest',type=Path)
    args = parser.parse_args()
    build(args.source,args.dest)
