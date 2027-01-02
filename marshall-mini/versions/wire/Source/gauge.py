"""Check the spring catch fit across the original grille and cartridge rim."""
import Wire
from Wire import *
def coupon(n,seat):
    b=block(-5,5,-15.50,15.50,0,2.10,1.45)
    b=wp(b).faces('<Z').edges().chamfer(.24).val()
    edge=block(-5,5,8.65,15.5,0,2.35,1.38)
    rail=block(-4.6,4.6,inside,8.65,1.98,seat,.22)
    rail=wp(rail).faces('>Z').edges().chamfer(.18).val()
    b=b.fuse(*pair(edge),*pair(rail),*pair(flexure(0.)))
    for x in ([0] if n==1 else [-1.65,1.65]):
        b=b.cut(cq.Solid.makeCylinder(1.04,3.2,cq.Vector(x,0,-.2)))
    return b.clean()
if __name__=='__main__':
    for n,z in enumerate([10.88,10.88],1):
        if n==2: Wire.D,Wire.hook_z=15.68,14.20
        store(coupon(n,z),'Gauge-0'+str(n))
