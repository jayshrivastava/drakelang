#!/usr/bin/env bash
set -euo pipefail

python3 -m PyInstaller --clean drake.spec

cat > dist/drake <<'EOF'
#!/usr/bin/env bash
set -euo pipefail

DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
exec "$DIR/drake_app/drake" "$@"
EOF

chmod +x dist/drake
