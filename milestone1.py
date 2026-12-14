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
minx = min(ca[0] for ca in care_areas)
miny = min(ca[1] for ca in care_areas)
maxx = max(ca[0] + ca[2] for ca in care_areas)
maxy = max(ca[1] + ca[3] for ca in care_areas)
apothem=side//2*math.tan(math.degrees(180))
area=((3*math.sqrt(3))//2)*(side**2)
euc=math.sqrt(((maxx**2)-(minx**2))+((maxy**2)-(miny**2)))
cx=side/2
cy=side/2

def gridspace(py,px):
    if cx<=maxx and cy<=maxy:
        return True 
    else:
        return False
print(minx,miny,maxx,maxy)



print(cx,cy)
