"""Bake player collision columns in local OBJ coordinates for the TNT03A2 rock meshes."""
from collections import Counter
from pathlib import Path
import math

ROOT = Path(__file__).resolve().parents[1] / "tutnt"



def mesh(name):
    vertices, faces = [], []
    for line in (ROOT / "models/cavern" / (name + ".obj")).read_text().splitlines():
        fields = line.split()
        if fields[:1] == ["v"]:
            x, z, back = map(float, fields[1:])
            vertices.append((x, -back, z))
        elif fields[:1] == ["f"]:
            faces.append(tuple(int(field.split("/")[0]) - 1 for field in fields[1:]))
    return vertices, faces


def bake(name, normal=None):
    step = 24 if normal else 16
    verts, faces = mesh(name)
    if normal:
        # Project the two open perimeter loops onto the supporting BSP wall.
        # The origin sits twelve units in front of that wall.
        edges = Counter(tuple(sorted((a, b))) for face in faces
                        for a, b in zip(face, face[1:] + face[:1]))
        back = len(verts)
        for x, y, z in verts[:]:
            depth = x * normal[0] + y * normal[1] + 12
            verts.append((x - depth * normal[0], y - depth * normal[1], z))
        for (a, b), count in edges.items():
            if count == 1:
                faces.extend(((a, b, b + back), (a, b + back, a + back)))
    # Intersect a vertical ray through each block's centre with the closed rock.
    # The wall itself is vertical and needs no triangles for this intersection.
    hits = {}
    for ia, ib, ic in faces:
        a, b, c = verts[ia], verts[ib], verts[ic]
        bx, by, cx, cy = b[0]-a[0], b[1]-a[1], c[0]-a[0], c[1]-a[1]
        det = bx * cy - by * cx
        if abs(det) < 1e-7:
            continue
        def cells(axis):
            vals = (a[axis], b[axis], c[axis])
            return range(math.ceil(min(vals)/step), math.floor(max(vals)/step)+1)
        for i in cells(0):
            for j in cells(1):
                x, y = step*i, step*j
                if normal and x*normal[0]+y*normal[1] < -12:
                    continue
                u = ((x-a[0])*cy - (y-a[1])*cx) / det
                v = (bx*(y-a[1]) - by*(x-a[0])) / det
                if min(u, v, 1-u-v) >= -1e-8:
                    z = a[2] + u*(b[2]-a[2]) + v*(c[2]-a[2])
                    hits.setdefault((x,y), set()).add(round(z, 4))
    result = []
    for (x,y), zs in sorted(hits.items()):
        heights = sorted(zs)
        assert len(heights)%2 == 0, (name,x,y,heights)
        for bottom, top in zip(heights[::2], heights[1::2]):
            low, high = math.ceil(bottom), math.floor(top)
            if high > low:
                result.append(f"{x} {y} {low} {high} {step//2}")
    return result


def main():
    import json
    windows = json.loads((ROOT / "cavern/skyrooms.json").read_text())["windows"]
    for name, normal in (("fissure_0", windows[0]["normal"]),
                         ("fissure_1", windows[1]["normal"]), ("fall_cheek_b", None)):
        rows = bake(name, normal)
        (ROOT / "cavern" / (name + "-clip.txt")).write_text("\n".join(rows)+"\n", encoding="ascii")
        print(name, len(rows), "collision columns")


if __name__ == "__main__":
    main()
