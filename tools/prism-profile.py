#!/usr/bin/env python3
"""The Prism Launcher profile zip of a platform, so importing it leaves nothing to fill in by hand.

It holds platforms/<platform>/instance.cfg (memory, pre-launch command) with the profile name and the pack URL filled
in, the Minecraft and Forge versions and options.txt of the built pack (packwiz keeps an existing options.txt, so the
instance starts with the whole file), the logo and packwiz-installer-bootstrap. tools/build.py calls publish() for
every platform whose launcher is prism.

Prism imports the zip from a file or a URL (Add Instance, Import). The zip holds no secret.
Usage (from the repo root, after tools/build.py): python3 -I tools/prism-profile.py -o <file.zip> --url <pack.toml URL>
       [--name <profile name>] [--platform <name>]   (default platform: pc)
"""
import argparse
import hashlib
import json
import os
import sys
import tomllib
import urllib.request
import zipfile

LOGO = 'images/logo.png'
# Prism installs the file of the instance root named after instance.cfg's iconKey
ICON = 'mc-dras-hu.png'

BOOTSTRAP_NAME = 'packwiz-installer-bootstrap.jar'
# https://github.com/packwiz/packwiz-installer-bootstrap/releases
# changelog: in release
BOOTSTRAP_URL = f'https://github.com/packwiz/packwiz-installer-bootstrap/releases/download/v0.0.3/{BOOTSTRAP_NAME}'
BOOTSTRAP_SHA256 = 'a8fbb24dc604278e97f4688e82d3d91a318b98efc08d5dbfcbcbcab6443d116c'


def bootstrap_jar():
    with urllib.request.urlopen(BOOTSTRAP_URL) as r:
        jar = r.read()
    if hashlib.sha256(jar).hexdigest() != BOOTSTRAP_SHA256:
        sys.exit(f'{BOOTSTRAP_URL}: unexpected sha256')
    return jar


def mmc_pack(versions):
    return json.dumps({
        'formatVersion': 1,
        'components': [
            {'uid': 'net.minecraft', 'version': versions['minecraft'], 'important': True},
            {'uid': 'net.minecraftforge', 'version': versions['forge']},
        ],
    }, indent=4) + '\n'


def write_zip(path, source, pack_dir, name, pack_url):
    with open(os.path.join(pack_dir, 'pack.toml'), 'rb') as f:
        versions = tomllib.load(f)['versions']
    with open(os.path.join(source, 'instance.cfg')) as f:
        instance_cfg = f.read().replace('@NAME@', name).replace('@PACK_URL@', pack_url)
    jar = bootstrap_jar()
    os.makedirs(os.path.dirname(path) or '.', exist_ok=True)
    with zipfile.ZipFile(path, 'w', zipfile.ZIP_DEFLATED) as z:
        z.writestr('instance.cfg', instance_cfg)
        z.writestr('mmc-pack.json', mmc_pack(versions))
        z.write(LOGO, ICON)
        z.write(os.path.join(pack_dir, 'options.txt'), '.minecraft/options.txt')
        z.writestr(f'.minecraft/{BOOTSTRAP_NAME}', jar)


def publish(source, output, url, pack_url, pack_dir, logo_url, profile):
    """The platform's zip under output (Prism's import suggests the file name as the profile name) and its URL."""
    write_zip(os.path.join(output, profile['zip']), source, pack_dir, profile['name'], pack_url)
    return {'zip_url': url + profile['zip']}


def main():
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument('-o', '--output', required=True, help='zip file to write')
    parser.add_argument('--url', required=True, help='pack.toml URL the profile follows')
    parser.add_argument('--platform', default='pc', help='platform of platforms/ (default: pc)')
    parser.add_argument('--name', help='profile name (default: the platform\'s)')
    parser.add_argument('--build', default='build', help='tools/build.py output dir (default: build)')
    args = parser.parse_args()
    source = os.path.join('platforms', args.platform)
    with open(os.path.join(source, 'platform.toml'), 'rb') as f:
        profile = tomllib.load(f)['profile']
    write_zip(args.output, source, os.path.join(args.build, 'pack', args.platform), args.name or profile['name'],
              args.url)
    print(args.output)


if __name__ == '__main__':
    main()
