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
print(euc)

