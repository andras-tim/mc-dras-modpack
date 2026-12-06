#!/usr/bin/env python3
"""Show the two QR codes that set up a phone, one after the other (press Enter in between).

1. The Amethyst::Dras APK of the latest release (its versioned file, looked up on GitHub): scan with the phone's
   camera, download, install.
2. The import link of this pack: scan after installing; the launcher adds the MC dras.hu profile and asks first.

Neither code holds a secret. Needs `qrencode`.
Usage: python3 -I tools/phone-qr.py [--ref <git tag or branch of the pack>]   (default: the released pack)
"""
import argparse
import json
import re
import shutil
import subprocess
import sys
import urllib.parse
import urllib.request

LATEST_RELEASE = 'https://api.github.com/repos/andras-tim/Amethyst-Android/releases/latest'
RAW = 'https://raw.githubusercontent.com/andras-tim/mc-dras-modpack/{ref}/'
# The released pack, the profile's own files and the site's logo, published by tools/site.py
RELEASED = 'https://mc.dras.hu/pack/'
RELEASED_PROFILE = 'https://mc.dras.hu/profiles/amethyst/'
RELEASED_LOGO = 'https://mc.dras.hu/assets/icons/logo.png'
PROFILE_NAME = 'MC dras.hu'
# Java heap of the profile: with 4 GB the game crashed in the GPU driver after 13-21 minutes on an 8 GB phone, with
# 3 GB it played without a crash (2026-12-06)
PROFILE_RAM_MB = 3072


def latest_apk():
    """(version, download URL) of the signed APK in the latest launcher release."""
    with urllib.request.urlopen(urllib.request.Request(LATEST_RELEASE, headers={'User-Agent': 'mc-dras-modpack'})) as r:
        release = json.load(r)
    for asset in release['assets']:
        # amethyst-dras-<version>.apk; up to 1.1.7-dras.12 amethyst-dras.apk
        if re.fullmatch(r'amethyst-dras(-[0-9].*)?\.apk', asset['name']):
            return release['tag_name'], asset['browser_download_url']
    sys.exit(f'No amethyst-dras APK in release {release["tag_name"]}')


def import_link(ref=None):
    if ref:
        raw = RAW.format(ref=ref)
        pack, icon, control = raw + 'pack.toml', raw + 'branding/profile-icon.png', raw + 'mc-dras-controls.json'
    else:
        pack = RELEASED + 'pack.toml'
        icon, control = RELEASED_LOGO, RELEASED_PROFILE + 'mc-dras-controls.json'
    query = urllib.parse.urlencode({
        'url': pack,
        'name': PROFILE_NAME,
        'icon': icon,
        'ram': PROFILE_RAM_MB,
        'control': control,
    }, safe=':/')  # plain URLs make the QR code smaller
    return 'amethyst://profile/import?' + query


def show(title, text):
    print(f'\n{title}\n{text}\n')
    subprocess.run(['qrencode', '-t', 'ANSIUTF8', '-m', '2', text], check=True)


def main():
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument('--ref', help='pack tag or branch the profile follows (default: the released pack)')
    args = parser.parse_args()
    if not shutil.which('qrencode'):
        sys.exit('qrencode is missing (apt / pkg install qrencode)')

    version, apk_url = latest_apk()
    show(f'1/2  Scan with the camera, download and install the APK ({version})', apk_url)
    input('Enter for the next code...')
    show('2/2  After installing: scan, open with Amethyst::Dras, confirm "Save"', import_link(args.ref))


if __name__ == '__main__':
    main()
