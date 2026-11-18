#!/usr/bin/env python3
"""Quét thư mục designs/ và ghi danh sách ảnh vào designs-list.js.

- File đã có trong danh sách cũ giữ nguyên thứ tự trình chiếu.
- File MỚI được thêm vào cuối (xếp A-Z); file đã bị xóa khỏi thư mục sẽ tự bị gỡ.
- Cảnh báo nếu có ảnh trùng nội dung (cùng hash).
"""
import hashlib, json, re, sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent
FOLDER = ROOT / "designs"
OUT = ROOT / "designs-list.js"
EXTS = {".png", ".jpg", ".jpeg", ".webp"}

if not FOLDER.is_dir():
    sys.exit(f"[LỖI] Không thấy thư mục: {FOLDER}\nHãy đặt build-list.py cùng cấp với thư mục 'designs'.")

on_disk = sorted((p.name for p in FOLDER.iterdir() if p.is_file() and p.suffix.lower() in EXTS),
                 key=str.lower)

old = []
if OUT.exists():
    old = re.findall(r'^\s*"((?:[^"\\]|\\.)*)"', OUT.read_text(encoding="utf-8"), re.M)
    old = [json.loads(f'"{n}"') for n in old]

disk_set = set(on_disk)
kept = [n for n in old if n in disk_set]
removed = [n for n in old if n not in disk_set]
added = [n for n in on_disk if n not in set(old)]
final = kept + added

body = ",\n".join("    " + json.dumps(n, ensure_ascii=False) for n in final)
OUT.write_text(
    "// FILE TỰ SINH bởi build-list.py — đừng sửa tay (chạy update-designs để cập nhật)\n"
    "window.DESIGN_FILES = [\n" + body + "\n];\n", encoding="utf-8")

print(f"Đã ghi {OUT.name}: {len(final)} ảnh (giữ {len(kept)}, thêm {len(added)}, gỡ {len(removed)})")
for n in added:   print("  + MỚI :", n)
for n in removed: print("  - GỠ  :", n)

# phát hiện ảnh trùng nội dung
seen, dups = {}, []
for n in final:
    h = hashlib.sha256()
    with open(FOLDER / n, "rb") as f:
        for chunk in iter(lambda: f.read(1 << 20), b""):
            h.update(chunk)
    d = h.hexdigest()
    if d in seen: dups.append((seen[d], n))
    else: seen[d] = n
if dups:
    print("\n[CẢNH BÁO] Ảnh trùng nội dung (nên xóa bớt 1 file):")
    for a, b in dups: print("  ", a, "==", b)
