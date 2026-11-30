#!/bin/sh
# Turns a checkout of Cal.diy into "Cwrdd". Run from this folder: sh apply-branding.sh <path to cal.diy>
# Fails loudly if Cal.diy has changed so much that the patch no longer fits – then the patch needs redoing by hand.
set -eu
CAL="$1"; HERE="$(cd "$(dirname "$0")" && pwd)"
git -C "$CAL" apply "$HERE/patches/stori-branding.patch"
P="$CAL/apps/web/public"
cp "$HERE/brand/logo-white.png" "$P/stori-logo-white.png"
cp "$HERE/brand/logo-red.png" "$P/stori-logo-red.png"
cp "$HERE/brand/icon-192.png" "$P/stori-icon.png"
cp "$HERE/brand/favicon.ico" "$P/favicon.ico"
cp "$HERE/brand/apple-touch-icon.png" "$P/apple-touch-icon.png"
cp "$HERE/brand/icon-64.png" "$P/favicon-16x16.png"
cp "$HERE/brand/icon-64.png" "$P/favicon-32x32.png"
for n in 192x192 256x256 384x384; do cp "$HERE/brand/icon-192.png" "$P/android-chrome-$n.png"; done
cp "$HERE/brand/icon-512.png" "$P/android-chrome-512x512.png"
# Link previews and app icons: our share images, Windows tiles, the preview title font, and the app's name on phones.
cp "$HERE/brand/og-image.png" "$P/og-image.png"
cp "$HERE/brand/social-bg-light-lines.jpg" "$P/social-bg-light-lines.jpg"
cp "$HERE/brand/social-bg-dark-lines.jpg" "$P/social-bg-dark-lines.jpg"
for f in mstile-70x70 mstile-144x144 mstile-150x150 mstile-310x150 mstile-310x310; do cp "$HERE/brand/$f.png" "$P/$f.png"; done
mkdir -p "$P/fonts" && cp "$HERE/brand/stori-serif.ttf" "$P/fonts/stori-serif.ttf"
cat > "$P/site.webmanifest" <<'JSON'
{
  "name": "Cwrdd – Stori Cymru",
  "short_name": "Cwrdd",
  "description": "Book a meeting with Stori Cymru.",
  "icons": [
    { "src": "/api/logo?type=android-chrome-192", "sizes": "192x192", "type": "image/png" },
    { "src": "/api/logo?type=android-chrome-256", "sizes": "256x256", "type": "image/png" },
    { "src": "/android-chrome-512x512.png", "sizes": "512x512", "type": "image/png" }
  ],
  "theme_color": "#efebe5",
  "background_color": "#efebe5",
  "display_override": ["minimal-ui"],
  "display": "standalone",
  "scope": "/",
  "start_url": "/"
}
JSON
sed -i 's#<TileColor>[^<]*</TileColor>#<TileColor>\#cb2c30</TileColor>#' "$P/browserconfig.xml"
rm -f "$P/safari-pinned-tab.svg"
# Wording: every "Cal.diy" in the on-screen text (all languages) becomes "Cwrdd".
find "$CAL/packages/i18n/locales" -name '*.json' -exec sed -i 's/Cal\.diy/Cwrdd/g; s/cal\.diy/Cwrdd/g' {} +
echo "Stori Cymru branding applied to $CAL"
