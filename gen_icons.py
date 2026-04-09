#!/usr/bin/env python3
import base64, os

svg_192 = '''<svg xmlns="http://www.w3.org/2000/svg" width="192" height="192" viewBox="0 0 192 192">
  <rect width="192" height="192" rx="40" fill="#8B3A2A"/>
  <circle cx="96" cy="78" r="34" fill="none" stroke="#FAF8F5" stroke-width="7"/>
  <line x1="96" y1="44" x2="96" y2="112" stroke="#FAF8F5" stroke-width="7" stroke-linecap="round"/>
  <line x1="62" y1="78" x2="130" y2="78" stroke="#FAF8F5" stroke-width="7" stroke-linecap="round"/>
  <rect x="44" y="124" width="104" height="8" rx="4" fill="#D4895A" opacity="0.8"/>
  <rect x="44" y="140" width="72" height="8" rx="4" fill="#D4895A" opacity="0.5"/>
  <rect x="44" y="156" width="88" height="8" rx="4" fill="#D4895A" opacity="0.3"/>
</svg>'''

svg_512 = svg_192.replace('width="192" height="192" viewBox="0 0 192 192"', 'width="512" height="512" viewBox="0 0 192 192"')

os.makedirs('icons', exist_ok=True)
with open('icons/icon-192.svg', 'w') as f:
    f.write(svg_192)
with open('icons/icon-512.svg', 'w') as f:
    f.write(svg_512)

# Create minimal PNG fallbacks using base64-encoded tiny PNGs
# 1x1 pixel PNG in rooibos color as placeholder
print("SVG icons created")
