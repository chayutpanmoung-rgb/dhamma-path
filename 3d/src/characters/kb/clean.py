# รวมจุดซ้อนที่ปลายแหลม (ไม่อย่างนั้นตอนย่อเหลี่ยมฝาปิดปลายจะหาย)
for o in gold+[q for q in cloth if q.name[:4] in('ibx','haft','grip','tw_l','thr1')]:
    bm=bmesh.new();bm.from_mesh(o.data);n0=len(bm.verts);bmesh.ops.remove_doubles(bm,verts=bm.verts,dist=2e-5)
    if len(bm.verts)<n0: bmesh.ops.dissolve_degenerate(bm,edges=bm.edges,dist=1e-6);bm.to_mesh(o.data)
    bm.free();[setattr(p,'use_smooth',True) for p in o.data.polygons]
