#!/usr/bin/env python3
import bz2
import gzip
import hashlib
import lzma
import os
import subprocess
from pathlib import Path

ROOT = Path(__file__).resolve().parent
DEBS_DIR = ROOT / "debs"

def hash_bytes(data: bytes):
    return {
        "md5": hashlib.md5(data).hexdigest(),
        "sha1": hashlib.sha1(data).hexdigest(),
        "sha256": hashlib.sha256(data).hexdigest(),
        "sha512": hashlib.sha512(data).hexdigest(),
    }

def main():
    deb_files = sorted(DEBS_DIR.glob("*.deb"))
    stanzas = []

    for deb in deb_files:
        control = subprocess.check_output(["dpkg-deb", "-f", str(deb)], text=True).strip()
        raw = deb.read_bytes()
        h = hash_bytes(raw)
        rel_path = f"debs/{deb.name}"
        stanza = (
            f"{control}\n"
            f"Filename: {rel_path}\n"
            f"Size: {len(raw)}\n"
            f"MD5sum: {h['md5']}\n"
            f"SHA1: {h['sha1']}\n"
            f"SHA256: {h['sha256']}\n"
            f"SHA512: {h['sha512']}\n"
        )
        stanzas.append(stanza)

    packages_bytes = ("\n".join(stanzas) + "\n").encode("utf-8")
    (ROOT / "Packages").write_bytes(packages_bytes)
    gz_bytes = gzip.compress(packages_bytes, compresslevel=9, mtime=0)
    (ROOT / "Packages.gz").write_bytes(gz_bytes)
    bz2_bytes = bz2.compress(packages_bytes, compresslevel=9)
    (ROOT / "Packages.bz2").write_bytes(bz2_bytes)
    xz_bytes = lzma.compress(packages_bytes)
    (ROOT / "Packages.xz").write_bytes(xz_bytes)

    artifacts = [
        ("Packages", packages_bytes),
        ("Packages.gz", gz_bytes),
        ("Packages.bz2", bz2_bytes),
        ("Packages.xz", xz_bytes),
    ]

    md5_lines = []
    sha1_lines = []
    sha256_lines = []
    for name, data in artifacts:
        h = hash_bytes(data)
        md5_lines.append(f" {h['md5']} {len(data):8d} {name}")
        sha1_lines.append(f" {h['sha1']} {len(data):8d} {name}")
        sha256_lines.append(f" {h['sha256']} {len(data):8d} {name}")

    release = "\n".join([
        "Origin: zeroahmed's Repo",
        "Label: zeroahmed's Repo",
        "Suite: stable",
        "Version: 1.0",
        "Codename: ios",
        "Architectures: iphoneos-arm iphoneos-arm64",
        "Components: main",
        "Description: Official Sileo, Zebra & Cydia repository for OneHandPlus, Soniq Music, and all tweaks/apps by zeroahmed (Rootful & Rootless).",
        "MD5Sum:",
        *md5_lines,
        "SHA1:",
        *sha1_lines,
        "SHA256:",
        *sha256_lines,
        "",
    ])
    (ROOT / "Release").write_text(release, encoding="utf-8")
    print(f"Generated Packages (+gz/bz2/xz) and Release for {len(deb_files)} packages.")

if __name__ == "__main__":
    main()
