#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"
dpkg-scanpackages -m debs > Packages
gzip -9c Packages > Packages.gz
bzip2 -9c Packages > Packages.bz2
echo "Repository index updated."
