"""import json
import math
with open("m11.json", "r") as file:
    data = json.load(file)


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
def hex(cx, cy, side, rx, ry, rw, rh):
  h = (side * math.sqrt(3)) / 2.0
  if (
      cx + side < rx
      or cx - side > rx + rw
      or cy + h < ry
      or cy - h > ry + rh
  ):
    return False
    if rx <= cx <= rx + rw and ry <= cy <= ry + rh:
        return True
    rcx, rcy = rx + rw / 2.0, ry + rh / 2.0
    dx, dy = abs(rcx - cx), abs(rcy - cy)
    if dx <= side and dy <= h:
    if dx <= side / 2.0 or (side - dx) * math.sqrt(3) >= dy:
      return True
    vertices = [
      (cx + side, cy),
      (cx + side / 2.0, cy + h),
      (cx - side / 2.0, cy + h),
      (cx - side, cy),
      (cx - side / 2.0, cy - h),
      (cx + side / 2.0, cy - h),
    ]
    for vx, vy in vertices:
        if rx <= vx <= rx + rw and ry <= vy <= ry + rh:
            return True
def bfs(cx,cy,dx,dy):
    cx+side/2.0,cyy-h
    cx-side /2.0,cy-h
    cx-side,cy
    for vx,vy oin vertices:
        if rx<=vx <=rx+rw and ry < =vy <=ry +rh :
            return True
rect=[minx,miny,maxx,maxy]

def interesect(rect,cx,cy):
    for vx,vy in ver

def gridspace(py,px):
    if cx<=maxx and cy<=maxy:
        return True 
    else:
        return False
print(minx,miny,maxx,maxy)

def hexagonpolygon(cx, cy, side, pointy=False):
  offset = math.pi / 6.0 if pointy else 0.0
  return [
      (
          cx + side * math.cos(offset + i * math.pi / 3.0),
          cy + side * math.sin(offset + i * math.pi / 3.0),
      )
      for i in range(6)
  ]
#
def hex(cx,cy,side.pointy=False):
    off=math.pi/6.0 if pointy else 0.0
    return [
        (
            cx+side*math.cos(off+i*math.pi/3.0),
            cy+side*math.sin(off+i*math.pi/3.0),
        )
    ]
def centres(rect,vertices):
    for i in range(len(vertices)):
        if vertices[0]<=rx and rx+rw :
            return True
        elif vertices[1]<=ry and ry+rw:

def 
def hex_polygon(cx, cy, side, pointy=False):
  offset = math.pi / 6.0 if pointy else 0.0
  return [
      (
          cx + side * math.cos(offset + i * math.pi / 3.0),
          cy + side * math.sin(offset + i * math.pi / 3.0),
      )
      for i in range(6)
  ]
def bfs(rect,cy,cx,rw,ry,rw,rh):
    for i in range(len(vertices)):
        if vertices[i]<= rx and rx"""
from collections import deque
import json
import math

def hexpoly(cx, cy, side, pointy=False):
    off = math.pi/6.0 if pointy else 0.0
    return [
        (
            cx + side*math.cos(off + i*math.pi/3.0),
            cy + side*math.sin(off + i*math.pi/3.0),
        )
        for i in range(6)
    ]

def cliparea(poly, rx, ry, rw, rh):
    def clip(pts, inside, inter):
        res = []
        for i in range(len(pts)):
            cur, prev = pts[i], pts[i-1]
            if inside(cur):
                if not inside(prev):
                    res.append(inter(prev, cur))
                res.append(cur)
            elif inside(prev):
                res.append(inter(prev, cur))
        return res
    pts = poly
    pts = clip(pts,lambda p: p[0] >= rx,lambda a, b: (rx, a[1] + (b[1]-a[1])*(rx-a[0])/(b[0]-a[0])),)
    pts = clip(pts,lambda p: p[0] <= rx+rw,lambda a, b: (rx+rw, a[1] + (b[1]-a[1])*(rx+rw-a[0])/(b[0]-a[0])),)
    pts = clip(pts,lambda p: p[1] >= ry,lambda a, b: (a[0] + (b[0]-a[0])*(ry-a[1])/(b[1]-a[1]), ry),)
    pts = clip(pts,lambda p: p[1] <= ry+rh,lambda a, b: (a[0] + (b[0]-a[0])*(ry+rh-a[1])/(b[1]-a[1]), ry+rh),)
    if len(pts) < 3:
        return 0.0
    area = 0.0
    for i in range(len(pts)):
        x1, y1 = pts[i]
        x2, y2 = pts[(i+1)%len(pts)]
        area += x1*y2 - x2*y1
    return abs(area)/2.0

def covarea(cx, cy, side, areas, pointy=False):
    poly = hexpoly(cx, cy, side, pointy=pointy)
    tot = 0.0
    for rx, ry, rw, rh in areas:
        if cx+side < rx or cx-side > rx+rw or cy+side < ry or cy-side > ry+rh:
            continue
        tot += cliparea(poly, rx, ry, rw, rh)
    return tot

def gridparams(side, err=0):
    if err > 0:
        pitch = side*math.sqrt(3) - 2.0*err
        dx = pitch*math.sqrt(3)/2.0
        dy = pitch
        ox = 0.0
        oy = -pitch/6.0
        return dx, dy, ox, oy, True
    else:
        dx = 1.5*side
        dy = side*math.sqrt(3)
        ox = 0.0
        oy = dy/6.0
        return dx, dy, ox, oy, False

def nearhex(cx, cy, dx, dy):
    return [
        (cx, cy+dy),
        (cx, cy-dy),
        (cx+dx, cy+dy/2.0),
        (cx+dx, cy-dy/2.0),
        (cx-dx, cy+dy/2.0),
        (cx-dx, cy-dy/2.0),
    ]

def findnear(x, y, dx, dy, ox, oy):
    col = round((x-ox)/dx)
    sx = ox + col*dx
    yoff = oy + (dy/2.0 if col%2 != 0 else 0.0)
    row = round((y-yoff)/dy)
    sy = yoff + row*dy
    return sx, sy

def bfsgrid(side, areas, err=0, ox=None, oy=None):
    dx, dy, dox, doy, pointy = gridparams(side, err)
    if ox is None:
        ox = dox
    if oy is None:
        oy = doy
    vis = set()
    ctrs = []
    for rx, ry, rw, rh in areas:
        sx, sy = findnear(rx, ry, dx, dy, ox, oy)
        cands = [(sx, sy)] + nearhex(sx, sy, dx, dy)
        q = deque()
        for cx, cy in cands:
            key = (round(cx, 6), round(cy, 6))
            if key not in vis and covarea(cx, cy, side, areas, pointy) > 1e-9:
                vis.add(key)
                q.append((cx, cy))
        while q:
            cx, cy = q.popleft()
            ctrs.append([round(cx, 6), round(cy, 6)])
            for nx, ny in nearhex(cx, cy, dx, dy):
                key = (round(nx, 6), round(ny, 6))
                if key not in vis and covarea(nx, ny, side, areas, pointy) > 1e-9:
                    vis.add(key)
                    q.append((nx, ny))
    return sorted(ctrs)

def covtar(side, areas, tar, err=0):
    dx, dy, dox, doy, pointy = gridparams(side, err)
    totarea = sum(rw*rh for _, _, rw, rh in areas)
    reqarea = totarea*(tar/100.0) - 1e-9
    xoffs = [0.0, side/4.0, side/2.0, 3.0*side/4.0]
    yoffs = [doy, 0.0, dy/4.0, -dy/4.0, dy/3.0, -dy/3.0, dy/2.0]
    best = None
    bscore = None
    for ox in xoffs:
        for oy in yoffs:
            hexes = bfsgrid(side, areas, err, ox=ox, oy=oy)
            scored = []
            for cx, cy in hexes:
                cov = covarea(cx, cy, side, areas, pointy)
                if cov > 1e-9:
                    scored.append((round(cov, 6), cx, cy))
            scored.sort(key=lambda item: (-item[0], -item[1], item[2]))
            acc = 0.0
            chosen = []
            for cov, cx, cy in scored:
                chosen.append([cx, cy])
                acc += cov
                if acc >= reqarea:
                    break
            if acc >= reqarea:
                score = (len(chosen), -round(acc, 6))
                if bscore is None or score < bscore:
                    bscore = score
                    best = sorted(chosen)
    return best if best is not None else []

with open("m1.json", "r") as f:
    data = json.load(f)
if isinstance(data, dict):
    data = [data]
res = []
for item in data:
    side = item["side"]
    areas = item["care_areas"]
    err = item.get("stage_error", 0)
    tar = item.get("coverage_target", None)
    if tar is not None:
        ctrs = covtar(side, areas, tar, err)
    else:
        ctrs = bfsgrid(side, areas, err)
    res.append(ctrs)
if len(res) == 1:
    pairs = [f"[{cx:.6f}, {cy:.6f}]" for cx, cy in res[0]]
    out = "[\n" + ",\n".join(pairs) + "\n]"
else:
    lines = ["["]
    for idx, ctrs in enumerate(res):
        pairs = [f"[{cx:.6f}, {cy:.6f}]" for cx, cy in ctrs]
        comma = "," if idx < len(res)-1 else ""
        lines.append(f"[{', '.join(pairs)}]{comma}")
    lines.append("]")
    out = "\n".join(lines)
print(out)
with open("output.json", "w") as f:
    f.write(out)
