"""Run locally: python3 .github/scripts/check_profile.py"""
from pathlib import Path
import importlib.util
import re
import xml.etree.ElementTree as ET

root = Path(__file__).resolve().parents[2]
readme = (root / 'README.md').read_text()
for marker in ('LIVE', 'INDEX', 'STAMP'):
    assert readme.count(f'<!-- AUTO:{marker} -->') == 1, marker
    assert readme.count(f'<!-- /AUTO:{marker} -->') == 1, marker
for path in re.findall(r'src="(assets/[^"]+)"', readme):
    assert (root / path).is_file(), path
for path in (root / 'assets').rglob('*.svg'):
    ET.parse(path)
spec = importlib.util.spec_from_file_location('profile', root / '.github/scripts/generate.py')
profile = importlib.util.module_from_spec(spec)
spec.loader.exec_module(profile)
sample = [{'live': 'https://example.com'}, {'live': ''}]
svg = ET.fromstring(profile.stats_svg(sample))
assert '2 repositori publik dan 1 proyek' in svg.attrib['aria-label']
assert 'animate' not in profile.stats_svg(sample)
for marker in ('LIVE', 'INDEX', 'STAMP'):
    assert profile.inject(readme, marker, 'PROFILE_CHECK').count('PROFILE_CHECK') == 1
assert (root / 'assets/craft.gif').read_bytes().startswith((b'GIF87a', b'GIF89a'))
print('OK: local assets, SVG, GIF, stats counts, automatic update markers')
