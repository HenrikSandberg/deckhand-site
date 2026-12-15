#!/usr/bin/env python3
"""Builds 3d/tutor-needle.glb: the brand mark's compass needle as a faceted 3D blade, plus a thin ring.

No dependencies. Run from brand/tutor:  python3 tools/build_needle.py
Nodes: "Needle" (spin this), "Ring" (counter-spin or hide). Units: metres, needle 0.2 m tall.
Material uses KHR_materials_iridescence where the renderer supports it (three.js, Blender,
RealityKit via conversion ignores it); apps should apply the Tutor film shader instead.
"""
import json, math, struct, pathlib

H = 0.1  # half height
# Profile along y (top to bottom): (y, half-width). Mirrors the mark: long upper blade, notch, lower blade.
PROFILE = [(1.00, 0.0), (0.30, 0.17), (0.12, 0.10), (0.04, 0.05), (-0.04, 0.10), (-0.16, 0.10), (-1.00, 0.0)]
DEPTH = 0.42  # blade thickness relative to width
SIDES = [(1, 0), (0, DEPTH), (-1, 0), (0, -DEPTH)]  # diamond cross-section


def needle():
    rings = []
    for y, w in PROFILE:
        rings.append([(sx * w * H, y * H, sz * w * H) for sx, sz in SIDES])
    tris = []
    for a, b in zip(rings, rings[1:]):
        for i in range(4):
            j = (i + 1) % 4
            p0, p1, q0, q1 = a[i], a[j], b[i], b[j]
            for t in ((p0, q0, p1), (p1, q0, q1)):
                if area(t) > 1e-12:
                    tris.append(t)
    return tris


def ring(R=0.075, r=0.0018, n=96, m=12):
    tris = []
    def pt(u, v):
        cu, su, cv, sv = math.cos(u), math.sin(u), math.cos(v), math.sin(v)
        return ((R + r * cv) * cu, r * sv, (R + r * cv) * su)
    for i in range(n):
        for k in range(m):
            u0, u1 = 2 * math.pi * i / n, 2 * math.pi * (i + 1) / n
            v0, v1 = 2 * math.pi * k / m, 2 * math.pi * (k + 1) / m
            a, b, c, d = pt(u0, v0), pt(u1, v0), pt(u0, v1), pt(u1, v1)
            tris += [(a, c, b), (b, c, d)]
    return tris


def sub(a, b): return tuple(x - y for x, y in zip(a, b))
def cross(a, b): return (a[1]*b[2]-a[2]*b[1], a[2]*b[0]-a[0]*b[2], a[0]*b[1]-a[1]*b[0])
def area(t): c = cross(sub(t[1], t[0]), sub(t[2], t[0])); return math.sqrt(sum(x*x for x in c))
def norm(v): l = math.sqrt(sum(x*x for x in v)) or 1; return tuple(x / l for x in v)


def flat(tris, smooth_center=None):
    pos, nor = [], []
    for t in tris:
        n = norm(cross(sub(t[1], t[0]), sub(t[2], t[0])))
        for p in t:
            pos.append(p)
            if smooth_center is not None:  # torus: smooth normals around the tube
                R = smooth_center
                d = math.hypot(p[0], p[2]) or 1
                c = (p[0] / d * R, 0, p[2] / d * R)
                nor.append(norm(sub(p, c)))
            else:
                nor.append(n)
    return pos, nor


def main():
    meshes = [("Needle", *flat(needle()), 0), ("Ring", *flat(ring(), 0.075), 1)]
    blob, views, accessors, gmeshes, nodes = bytearray(), [], [], [], []
    for name, pos, nor, mat in meshes:
        idx = []
        for arr in (pos, nor):
            off = len(blob)
            for v in arr:
                blob += struct.pack('<3f', *v)
            views.append({"buffer": 0, "byteOffset": off, "byteLength": len(blob) - off, "target": 34962})
            acc = {"bufferView": len(views) - 1, "componentType": 5126, "count": len(arr), "type": "VEC3"}
            if arr is pos:
                acc["min"] = [min(v[i] for v in arr) for i in range(3)]
                acc["max"] = [max(v[i] for v in arr) for i in range(3)]
            accessors.append(acc); idx.append(len(accessors) - 1)
        gmeshes.append({"name": name, "primitives": [{"attributes": {"POSITION": idx[0], "NORMAL": idx[1]}, "material": mat}]})
        nodes.append({"name": name, "mesh": len(gmeshes) - 1})
    while len(blob) % 4: blob += b'\0'
    gltf = {
        "asset": {"version": "2.0", "generator": "deckhand brand/tutor/tools/build_needle.py"},
        "extensionsUsed": ["KHR_materials_iridescence"],
        "scene": 0, "scenes": [{"name": "Tutor", "nodes": [0, 1]}], "nodes": nodes, "meshes": gmeshes,
        "materials": [
            {"name": "TutorFilm", "pbrMetallicRoughness": {"baseColorFactor": [0.651, 0.969, 0.929, 1], "metallicFactor": 0.85, "roughnessFactor": 0.18},
             "extensions": {"KHR_materials_iridescence": {"iridescenceFactor": 1.0, "iridescenceIor": 1.4, "iridescenceThicknessMaximum": 650}}},
            {"name": "TutorRing", "pbrMetallicRoughness": {"baseColorFactor": [0.322, 0.851, 0.839, 1], "metallicFactor": 0.6, "roughnessFactor": 0.3},
             "emissiveFactor": [0.10, 0.35, 0.34]}],
        "buffers": [{"byteLength": len(blob)}], "bufferViews": views, "accessors": accessors,
    }
    j = json.dumps(gltf, separators=(',', ':')).encode()
    while len(j) % 4: j += b' '
    out = pathlib.Path(__file__).resolve().parent.parent / '3d' / 'tutor-needle.glb'
    out.write_bytes(struct.pack('<III', 0x46546C67, 2, 12 + 8 + len(j) + 8 + len(blob)) +
                    struct.pack('<II', len(j), 0x4E4F534A) + j + struct.pack('<II', len(blob), 0x004E4942) + bytes(blob))
    print(out, out.stat().st_size, 'bytes')


if __name__ == '__main__':
    main()
