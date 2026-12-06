#!/usr/bin/env python3
"""Write servers.dat, the multiplayer server list (every pack update replaces it), as Minecraft's uncompressed NBT.

Usage (from the repo root): python3 -I tools/servers-dat.py [address], then tools/packwiz refresh in pack/client
- no address: the live server, what a release must carry (CI regenerates the file and fails on a difference)
- an address, e.g. 127.0.0.1: a local test only, never committed; run it again without one after the test
"""
import struct
import sys

SERVER_NAME = 'MC dras.hu'
SERVER_ADDRESS = 'mc-srv.dras.hu:40287'
TAG_END, TAG_STRING, TAG_LIST, TAG_COMPOUND = 0, 8, 9, 10


def name(text):
    data = text.encode('utf-8')
    return struct.pack('>H', len(data)) + data


def string(key, value):
    return bytes([TAG_STRING]) + name(key) + name(value)


def main():
    address = sys.argv[1] if len(sys.argv) > 1 else SERVER_ADDRESS
    server = string('name', SERVER_NAME) + string('ip', address) + bytes([TAG_END])
    servers = bytes([TAG_LIST]) + name('servers') + bytes([TAG_COMPOUND]) + struct.pack('>i', 1) + server
    with open('pack/client/servers.dat', 'wb') as f:
        f.write(bytes([TAG_COMPOUND]) + name('') + servers + bytes([TAG_END]))


if __name__ == '__main__':
    main()
