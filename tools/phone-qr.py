#!/usr/bin/env python3
"""The Amethyst::Dras launcher of a platform: its import link, and the two QR codes that set up a phone.

1. The Amethyst::Dras APK of the latest release (its versioned file, looked up on GitHub): scan with the phone's
   camera, download, install.
2. The import link of the platform's released pack: scan after installing; the launcher adds the profile and asks
   first.

The profile's values come from platforms/<platform>/platform.toml [profile]; tools/build.py calls publish() for every
platform whose launcher is amethyst (its --serve prints the link of an unreleased build). Neither code holds a secret.
Needs `qrencode`.
Usage (from the repo root): python3 -I tools/phone-qr.py [--platform <name>]   (default: android)
"""
import argparse
import json
import os
import re
import shutil
import subprocess
import sys
import tomllib
import urllib.parse
import urllib.request

LATEST_RELEASE = 'https://api.github.com/repos/andras-tim/Amethyst-Android/releases/latest'
SITE_URL = 'https://mc.dras.hu/'


def latest_apk():
    """(version, download URL) of the signed APK in the latest launcher release."""
    with urllib.request.urlopen(urllib.request.Request(LATEST_RELEASE, headers={'User-Agent': 'mc-dras-modpack'})) as r:
        release = json.load(r)
    for asset in release['assets']:
        # amethyst-dras-<version>.apk; up to 1.1.7-dras.12 amethyst-dras.apk
        if re.fullmatch(r'amethyst-dras(-[0-9].*)?\.apk', asset['name']):
            return release['tag_name'], asset['browser_download_url']
    sys.exit(f'No amethyst-dras APK in release {release["tag_name"]}')


def import_link(pack_url, logo_url, control_url, profile):
    query = urllib.parse.urlencode({
        'url': pack_url,
        'name': profile['name'],
        'icon': logo_url,
        'ram': profile['ram_mb'],
        'control': control_url,
    }, safe=':/')  # plain URLs make the QR code smaller
    return 'amethyst://profile/import?' + query


def publish(source, output, url, pack_url, pack_dir, logo_url, profile):
    """The platform's launcher files under output (the control layout) and its values for the install page."""
    os.makedirs(output, exist_ok=True)
    shutil.copy(os.path.join(source, profile['control']), output)
    return {'link': import_link(pack_url, logo_url, url + profile['control'], profile), 'ram_mb': profile['ram_mb']}


def show(title, text):
    print(f'\n{title}\n{text}\n')
    subprocess.run(['qrencode', '-t', 'ANSIUTF8', '-m', '2', text], check=True)


def main():
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument('--platform', default='android', help='platform of platforms/ (default: android)')
    args = parser.parse_args()
    if not shutil.which('qrencode'):
        sys.exit('qrencode is missing (apt / pkg install qrencode)')
    with open(os.path.join('platforms', args.platform, 'platform.toml'), 'rb') as f:
        profile = tomllib.load(f)['profile']
    link = import_link(f'{SITE_URL}pack/{args.platform}/pack.toml', f'{SITE_URL}images/logo.png',
                       f'{SITE_URL}platforms/{args.platform}/{profile["control"]}', profile)

    version, apk_url = latest_apk()
    show(f'1/2  Scan with the camera, download and install the APK ({version})', apk_url)
    input('Enter for the next code...')
    show('2/2  After installing: scan, open with Amethyst::Dras, confirm "Save"', link)


if __name__ == '__main__':
    main()
