import json
import math
with open("m11.json", "r") as file:
    data = json.load(file)

side = data[0]['side']
care_areas = data[0]['care_areas']
minx=0
miny=0
maxx=0
maxy=0

for i in range(len(care_areas)):
    for j in range(len(care_areas[0])):
        if minx>care_areas[i][0]:
            minx=care_areas[i][0]
        elif miny>care_areas[i][1]:
            miny=care_areas[i][1]
        elif maxx< care_areas[i][0]+care_areas[i][2]:
            maxx=care_areas[i][0]+care_areas[i][2]
        elif maxy < care_areas[i][1]+care_areas[i][3]:
            maxy=care_areas[i][1]+care_areas[i][3]
rect=[minx,miny,maxx,maxy]
area=((3*math.sqrt(3))//2)*(side**2)
euc=math.sqrt(((maxx**2)-(minx**2))+((maxy**2)-(miny**2)))
apothem=side//2*math.tan(math.degrees(180))
cx=side/2
cy=side/2
dx=1.5*side                       
dy=2*apothem                      
ybase=apothem/3  

def point_in_hex(px, py, cx, cy, s, ap):
    dx_val = abs(px - cx)
    dy_val = abs(py - cy)
    return (
        dy_val <= ap + 1e-9
        and dx_val <= s + 1e-9
        and (math.sqrt(3) * dx_val + dy_val) <= (math.sqrt(3) * s + 1e-9)
    )

def segments_intersect(A, B, C, D):
    def orient(P, Q, R):
        return (Q[0] - P[0]) * (R[1] - P[1]) - (Q[1] - P[1]) * (R[0] - P[0])
    return (orient(A, B, C) * orient(A, B, D) < 0) and (orient(C, D, A) * orient(C, D, B) < 0)



print(euc)
