import hashlib, sys, zipfile, json, collections
from pathlib import Path
def digest(data):
    return hashlib.sha256(data).hexdigest()
def archive(path, expected):
    if digest(Path(path).read_bytes()) != expected:
        raise SystemExit('archive hash mismatch')
    return zipfile.ZipFile(path)
target = archive(sys.argv[1], '7e6199fb7a5bba7dc67d8d438440aa03c6a7c8729b279831c64807fafcd4b74f')
core = archive(sys.argv[2], '4cab34ed6736aa25bdae615ce7a2acfa18bd30e1a2ac0dce924a395726360dc5')
ext = archive(sys.argv[3], '7e191a9a8ecbfd3a9e143ee99d3c9115e4ac9151eb7ca31ca5987030e18e3c3e')
indexes = {}
for source, z in [('core',core), ('extension',ext)]:
    for i in z.infolist():
        if not i.is_dir():
            indexes.setdefault(digest(z.read(i)), []).append([source,i.filename])
for i in target.infolist():
    if i.is_dir():
        continue
    p = i.filename
    if p.startswith('FlyBird8/game/extension/无名AI/'):
        section, z, rel = 'extension', ext, p[len('FlyBird8/game/extension/无名AI/'):]
    elif p.startswith('FlyBird8/game/'):
        section, z, rel = 'core', core, p[len('FlyBird8/game/'):]
    else:
        section, z, rel = 'kit', None, p[len('FlyBird8/'):]
    wanted = digest(target.read(i))
    official = digest(z.read(rel)) if z and rel in z.NameToInfo else None
    matches = indexes.get(wanted, [])
    state = 'exact' if official == wanted else 'relocated' if matches else 'different' if official else 'absent'
    print(json.dumps([section,rel,state,wanted,official,matches],ensure_ascii=False))
