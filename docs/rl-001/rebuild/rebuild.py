"""Rebuild only verified files. Usage: python3 rebuild.py core.zip ext.zip test-kit NEW_DIR"""
import hashlib
import json
import sys
import zipfile
from collections import Counter
from pathlib import Path

def sha(data):
    return hashlib.sha256(data).hexdigest()

def identity(data, path):
    newline = b'\r\n' if b'\r\n' in data else b'\n'
    lines = data.split(newline)
    indent = b'\t' if path.startswith('src/') else b'  '
    lines[3:3] = [b'function getIdentityChoiceCount(identity) {',
                  indent + b'const key = `choice_${identity}`;',
                  indent + b'return get.config(key) ?? lib.mode.identity.config[key]?.init;', b'}', b'']
    result = newline.join(lines)
    for actor in (b'link', b'game.me.identity', b'currentPlayer.identity'):
        result = result.replace(b'get.config(`choice_${' + actor + b'}`)', b'getIdentityChoiceCount(' + actor + b')')
    return result

def convert(data, rule, path):
    if rule == 'lf':
        return data.replace(b'\r\n', b'\n')
    if rule == 'crlf':
        return data.replace(b'\r\n', b'\n').replace(b'\n', b'\r\n')
    if rule == 'identity':
        return identity(data, path)
    if isinstance(rule, list) and rule[0] == 'delete':
        return data[:rule[1]] + data[rule[1]+rule[2]:]
    if rule != 'copy':
        raise ValueError(rule)
    return data

def main():
    core, ext, kit, output = map(Path, sys.argv[1:])
    manifest = json.loads(Path(__file__).with_name('sources.json').read_text(encoding='utf-8'))
    archives = {}
    for source, file in [('core',core), ('extension',ext)]:
        if sha(file.read_bytes()) != manifest['archives'][source]:
            raise SystemExit('Wrong release: ' + source)
        archives[source] = zipfile.ZipFile(file)
    output.mkdir(exist_ok=False)
    counts = Counter()
    for row in manifest['files']:
        dest, expected, source, member, rule = row
        counts[source] += 1
        if source == 'unresolved':
            continue
        data = (kit / member).read_bytes() if source == 'test-kit' else archives[source].read(member)
        data = convert(data,rule,member)
        if sha(data) != expected:
            raise SystemExit('Mismatch: ' + dest)
        target = output / dest
        target.parent.mkdir(parents=True, exist_ok=True)
        target.write_bytes(data)
    print(dict(counts))
    if counts['unresolved']:
        print('Partial reconstruction. Do not launch or publish this directory as a full package.')
        return 2
    return 0

if __name__ == '__main__':
    sys.exit(main())
