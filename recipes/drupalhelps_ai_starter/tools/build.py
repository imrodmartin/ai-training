"""Builds the recipe's content/ folder from tools/content.py and images/.

Run from anywhere: python3 tools/build.py   (standard library only)
Images listed in content.py but missing from images/ are skipped with a warning,
so you can build before the photos arrive. Rerun after adding them.
"""
import os, shutil, struct, sys, uuid

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
sys.path.insert(0, HERE)
from content import ARTICLES, IMAGES, USERS  # noqa: E402

NS = uuid.UUID("6f1c2d4e-2b7a-4c55-9d1e-7a3b8c0d4e21")
def uid_for(kind, key):
    return str(uuid.uuid5(NS, f"{kind}:{key}"))

def q(s):
    """Single-quoted YAML scalar."""
    return "'" + str(s).replace("'", "''") + "'"

def image_size(path):
    with open(path, "rb") as f:
        data = f.read()
    if data[:8] == b"\x89PNG\r\n\x1a\n":
        w, h = struct.unpack(">II", data[16:24])
        return w, h, "image/png"
    if data[:2] == b"\xff\xd8":
        i = 2
        while i < len(data):
            if data[i] != 0xFF:
                i += 1
                continue
            marker = data[i + 1]
            if marker in (0xC0, 0xC1, 0xC2):
                h, w = struct.unpack(">HH", data[i + 5:i + 9])
                return w, h, "image/jpeg"
            seg = struct.unpack(">H", data[i + 2:i + 4])[0]
            i += 2 + seg
    raise ValueError(f"Not a PNG or JPEG: {path}")

def write(path, text):
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w") as f:
        f.write(text)

out = os.path.join(ROOT, "content")
shutil.rmtree(out, ignore_errors=True)

# Users
for u in USERS:
    uu = uid_for("user", u["name"])
    write(f"{out}/user/{uu}.yml", f"""_meta:
  version: '1.0'
  entity_type: user
  uuid: {uu}
  default_langcode: en
default:
  name:
    -
      value: {q(u['name'])}
  mail:
    -
      value: {q(u['mail'])}
  init:
    -
      value: {q(u['mail'])}
  status:
    -
      value: true
  timezone:
    -
      value: UTC
  roles:
    -
      target_id: content_editor
""")

# Articles
for a in ARTICLES:
    nu = uid_for("node", a["title"])
    body = " ".join(line.strip() for line in a["body"].strip().splitlines())
    write(f"{out}/node/{nu}.yml", f"""_meta:
  version: '1.0'
  entity_type: node
  uuid: {nu}
  bundle: article
  default_langcode: en
default:
  title:
    -
      value: {q(a['title'])}
  uid:
    -
      target_id: 1
  status:
    -
      value: true
  promote:
    -
      value: true
  body:
    -
      value: {q(body)}
      format: basic_html
""")

# Images: a file entity plus an Image media item each. Alt text left empty on purpose (Lab 9B).
built, missing = 0, []
for img in IMAGES:
    src = os.path.join(ROOT, "images", img["file"])
    if not os.path.exists(src):
        missing.append(img["file"])
        continue
    w, h, mime = image_size(src)
    fu, mu = uid_for("file", img["file"]), uid_for("media", img["file"])
    write(f"{out}/file/{fu}.yml", f"""_meta:
  version: '1.0'
  entity_type: file
  uuid: {fu}
  default_langcode: en
default:
  uid:
    -
      target_id: 1
  filename:
    -
      value: {q(img['file'])}
  uri:
    -
      value: {q('public://' + img['file'])}
  filemime:
    -
      value: {mime}
  filesize:
    -
      value: {os.path.getsize(src)}
  status:
    -
      value: true
""")
    shutil.copy(src, f"{out}/file/{img['file']}")
    write(f"{out}/media/{mu}.yml", f"""_meta:
  version: '1.0'
  entity_type: media
  uuid: {mu}
  bundle: image
  default_langcode: en
  depends:
    {fu}: file
default:
  name:
    -
      value: {q(img['name'])}
  uid:
    -
      target_id: 1
  status:
    -
      value: true
  field_media_image:
    -
      entity: {fu}
      alt: ''
      title: ''
      width: {w}
      height: {h}
""")
    built += 1

print(f"{len(USERS)} users, {len(ARTICLES)} articles, {built} of {len(IMAGES)} images")
for m in missing:
    print(f"  missing, skipped: images/{m}")
