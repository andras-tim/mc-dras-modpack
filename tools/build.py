#!/usr/bin/env python3
"""Build every platform of platforms/*/platform.toml: its pack from the layers under pack/, its launcher files, the
images.

A platform's pack is its layers in order, each a packwiz pack of its own (pack/<layer>/): a later layer's file replaces
the same path of an earlier one, whole, with its `preserve` flag. The result is a standard packwiz pack with the name,
version and versions of pack/common/pack.toml.

Output (the same tree as the site's):
  <output>/pack/<platform>/      pack.toml, index.toml and the files
  <output>/platforms/<platform>/ what the platform's launcher (its `launcher` key) fetches, e.g. the Prism zip
  <output>/images/               the images
The launcher values the install page needs (links, URLs) are printed as JSON with --json.

--serve serves the output on the loopback and prints the phone's import link: an unreleased pack on a phone with the
debug app (the release app reads https only, the debug app plain http from the loopback too), reached through
`adb reverse`.

Usage (from the repo root): python3 -I tools/build.py [-o <dir>] [--base-url <URL>] [--json] [--serve [<port>]]
"""
import argparse
import functools
import hashlib
import http.server
import importlib.util
import json
import os
import shutil
import sys
import tomllib

PACK = 'pack'
COMMON = 'common'
PLATFORMS = 'platforms'
IMAGES = 'images'
SITE_URL = 'https://mc.dras.hu/'
# tools/<file> that makes a launcher's files from a platform, by the platform's `launcher` key
LAUNCHERS = {'amethyst': 'phone-qr.py', 'prism': 'prism-profile.py'}


def platforms():
    """{name: platform.toml} of every platform, sorted by name."""
    found = {}
    for name in sorted(os.listdir(PLATFORMS)):
        path = os.path.join(PLATFORMS, name, 'platform.toml')
        if os.path.isfile(path):
            with open(path, 'rb') as f:
                found[name] = tomllib.load(f)
    return found


def layer_files(layer):
    """{path: index entry} of a layer, from its index.toml (tools/packwiz refresh in the layer writes it)."""
    path = os.path.join(PACK, layer, 'index.toml')
    if not os.path.isfile(path):
        sys.exit(f'{path} is missing: an unknown layer, or tools/packwiz refresh was not run in it')
    with open(path, 'rb') as f:
        return {entry['file']: entry for entry in tomllib.load(f).get('files', [])}


def sha256(path):
    with open(path, 'rb') as f:
        return hashlib.sha256(f.read()).hexdigest()


def toml_string(value):
    return json.dumps(value, ensure_ascii=False)


def build_pack(name, layers, output):
    """Compose the layers into <output>/pack/<name>/, with index.toml and pack.toml written as packwiz writes them."""
    target = os.path.join(output, PACK, name)
    shutil.rmtree(target, ignore_errors=True)
    files = {}
    for layer in layers:
        for path, entry in layer_files(layer).items():
            source = os.path.join(PACK, layer, path)
            if sha256(source) != entry['hash']:
                sys.exit(f'{source}: changed since its index.toml, run tools/packwiz refresh in {PACK}/{layer}')
            files[path] = (source, entry)
    index = ['hash-format = "sha256"\n']
    for path in sorted(files):
        source, entry = files[path]
        os.makedirs(os.path.dirname(os.path.join(target, path)) or target, exist_ok=True)
        shutil.copyfile(source, os.path.join(target, path))
        index.append(f'\n[[files]]\nfile = {toml_string(path)}\nhash = "{entry["hash"]}"\n')
        if entry.get('metafile'):
            index.append('metafile = true\n')
        if entry.get('preserve'):
            index.append('preserve = true\n')
    index = ''.join(index).encode()
    with open(os.path.join(target, 'index.toml'), 'wb') as f:
        f.write(index)

    with open(os.path.join(PACK, COMMON, 'pack.toml'), 'rb') as f:
        common = tomllib.load(f)
    versions = ''.join(f'{key} = {toml_string(value)}\n' for key, value in sorted(common['versions'].items()))
    with open(os.path.join(target, 'pack.toml'), 'w', encoding='utf-8') as f:
        f.write(f'name = {toml_string(common["name"])}\n'
                f'author = {toml_string(common["author"])}\n'
                f'version = {toml_string(common["version"])}\n'
                f'pack-format = {toml_string(common["pack-format"])}\n\n'
                f'[index]\nfile = "index.toml"\nhash-format = "sha256"\nhash = "{hashlib.sha256(index).hexdigest()}"\n\n'
                f'[versions]\n{versions}')
    return common


def launcher_module(launcher):
    """The tools/ script of a launcher, as a module (its file name cannot be imported directly)."""
    if launcher not in LAUNCHERS:
        sys.exit(f'unknown launcher {launcher!r}, known: ' + ', '.join(LAUNCHERS))
    path = os.path.join(os.path.dirname(os.path.abspath(__file__)), LAUNCHERS[launcher])
    spec = importlib.util.spec_from_file_location(launcher, path)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


def build(output, base_url):
    """Build everything into output; {platform: launcher values} for the install page."""
    os.makedirs(output, exist_ok=True)
    shutil.rmtree(os.path.join(output, IMAGES), ignore_errors=True)
    shutil.copytree(IMAGES, os.path.join(output, IMAGES))
    values = {}
    for name, platform in platforms().items():
        common = build_pack(name, platform['layers'], output)
        values[name] = {'pack_url': f'{base_url}{PACK}/{name}/pack.toml', 'version': common['version']}
        if platform.get('launcher'):
            module = launcher_module(platform['launcher'])
            values[name].update(module.publish(
                source=os.path.join(PLATFORMS, name), output=os.path.join(output, PLATFORMS, name),
                url=f'{base_url}{PLATFORMS}/{name}/', pack_url=values[name]['pack_url'],
                pack_dir=os.path.join(output, PACK, name), logo_url=f'{base_url}{IMAGES}/logo.png',
                profile=platform.get('profile', {})))
    return values


def main():
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument('-o', '--output', default='build', help='output dir (default: build)')
    parser.add_argument('--base-url', default=SITE_URL, help=f'URL the output is served at (default: {SITE_URL})')
    parser.add_argument('--json', action='store_true', help='print the launcher values as JSON')
    parser.add_argument('--serve', type=int, nargs='?', const=8000, metavar='PORT',
                        help='serve the output on the loopback, for the debug app through adb (default port: 8000)')
    args = parser.parse_args()
    if not os.path.isdir(PLATFORMS):
        sys.exit('run it from the repo root')

    base_url = f'http://127.0.0.1:{args.serve}/' if args.serve else args.base_url
    values = build(args.output, base_url)
    if args.json:
        print(json.dumps(values, indent=2))
    else:
        print(f'{args.output}: ' + ', '.join(f'{name} {v["version"]}' for name, v in values.items()))
    if args.serve:
        print(f'\nOn the phone, with the debug app: adb reverse tcp:{args.serve} tcp:{args.serve}')
        for name, v in values.items():
            if 'link' in v:
                # the debug app has a scheme of its own, so it does not take the release app's links
                link = v['link'].replace('amethyst://', 'amethyst-debug://', 1)
                print(f"{name}: adb shell am start -a android.intent.action.VIEW -d '{link}'")
        print(f'Serving {args.output} at {base_url} (Ctrl-C stops it)', flush=True)
        handler = functools.partial(http.server.SimpleHTTPRequestHandler, directory=args.output)
        http.server.ThreadingHTTPServer(('127.0.0.1', args.serve), handler).serve_forever()


if __name__ == '__main__':
    main()
