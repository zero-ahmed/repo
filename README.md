# zeroahmed's Repo

Official unified **Sileo / Zebra / Cydia** APT repository for all tweaks and apps by **zeroahmed** (supports both **Rootful** `iphoneos-arm` and **Rootless** `iphoneos-arm64`).

## Add Repo URL
```
https://zero-ahmed.github.io/repo/
```

## Included Packages
- **OneHandPlus** (`com.zeroahmed.onehandplus` v1.0.2, iOS 9.0+ 64-bit) — [Source](https://github.com/zero-ahmed/OneHandPlus)
- **Soniq Music** (`com.zeroahmed.soniqmusic` v1.0.1, iOS 9.0+ 64-bit; widgets iOS 14+/16+) — [Source](https://github.com/zero-ahmed/SoniqMusic)
- **PixelOS 16** (`com.zeroahmed.pixelos16` v1.0.10, iOS 14.0+ arm64) — [Source](https://github.com/zero-ahmed/PixelOS16)
- **Little16 Plus** (`com.zeroahmed.little16` v1.1.2, iOS 15.0+ arm64) — [Source](https://github.com/zero-ahmed/Little16)
- **OxygenOS 14 Icons** (`com.zeroahmed.oxygenos14icons` v1.0.0, SnowBoard) — [Source](https://github.com/zero-ahmed/OxygenOS14Icons)

## Updating with New Releases
1. Copy new `.deb` files (`iphoneos-arm` and/or `iphoneos-arm64`) into `debs/`.
2. Run `./update_repo.py` to regenerate `Packages`, `Packages.gz`, `Packages.bz2`, `Packages.xz`, and `Release`.
3. Commit and push to `main`.

## Support / Donations
I'm not taking any donations for open-source stuff — I'm only available for hire. If you still want to donate, please donate to Gaza 🇵🇸
