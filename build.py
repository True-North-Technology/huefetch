"""Rebuild the public HueFetch MCP bundle with Python 3.12 or newer."""
from hashlib import sha256
from io import BytesIO
import json
from pathlib import Path
from urllib.request import urlopen
from zipfile import ZIP_DEFLATED, ZipFile, ZipInfo

HERE = Path(__file__).resolve().parent
MANIFEST = json.loads((HERE / 'manifest.json').read_text())
VERSION = MANIFEST['version']
ASSET = f'huefetch-{VERSION}.mcpb'
WEBSITE = MANIFEST['homepage']
REPO = MANIFEST['repository']['url']
CHECKSUM = '6567956a34eaa58f84b99d178bb4d4ceb4a5a0b0e1fadab5b8a65d89a37f5c1b'
FILES = (
    'server.py', 'mcp_usage.py', 'library_client.py', 'brand_audit.py', 'picker.py', 'elements.py', 'local_reader.py', 'screen.py',
    'web_source.py', 'web_color.py', 'palette.py', 'palette-core.js',
    'objects.py', 'objects_setup.py', 'OBJECTS.md', 'pyproject.toml', 'uv.lock',
    'reader/tesseract-core-lstm.js', 'reader/tesseract-core-lstm.wasm',
    'reader/eng.traineddata', 'reader/LICENSE', 'reader/LEPTONICA.txt', 'reader/NOTICE.md',
    'examples/subscribe.png', 'examples/coast.png', 'examples/light.png',
    'examples/dark.png', 'examples/tokens.json', 'verify.py',
)


def registry(digest):
    return {
        '$schema': 'https://static.modelcontextprotocol.io/schemas/2025-12-11/server.schema.json',
        'name': 'com.huefetch/huefetch',
        'title': 'HueFetch',
        'description': MANIFEST['description'],
        'repository': {'url': REPO, 'source': 'github'},
        'websiteUrl': WEBSITE,
        'version': VERSION,
        'icons': [{'src': WEBSITE + 'mark.svg', 'mimeType': 'image/svg+xml'}],
        'packages': [{
            'registryType': 'mcpb',
            'identifier': f'{REPO}/releases/download/v{VERSION}/{ASSET}',
            'version': VERSION,
            'fileSha256': digest,
            'transport': {'type': 'stdio'},
        }],
    }


def package(archive, out):
    if sha256(archive).hexdigest() != CHECKSUM:
        raise ValueError('The public ZIP checksum does not match this release.')
    out.mkdir(parents=True, exist_ok=True)
    target = out / ASSET
    with ZipFile(BytesIO(archive)) as source, ZipFile(target, 'w') as bundle:
        def add(name, value):
            entry = ZipInfo(name)
            entry.create_system = 3
            entry.external_attr = 0o100644 << 16
            bundle.writestr(entry, value, compress_type=ZIP_DEFLATED, compresslevel=9)

        for name in ('manifest.json', 'launcher.py', 'icon.png', 'README.md'):
            add(name, (HERE / name).read_bytes())
        for name in FILES:
            add(name, source.read(name))
    digest = sha256(target.read_bytes()).hexdigest()
    (out / 'server.json').write_text(json.dumps(registry(digest), indent=2) + '\n')
    (out / 'SHA256SUMS').write_text(f'{digest}  {ASSET}\n')


if __name__ == '__main__':
    with urlopen(f'{WEBSITE}huefetch-{VERSION}.zip', timeout=45) as response:
        package(response.read(8 * 1024 * 1024), HERE / 'dist')
    print(f'Built dist/{ASSET} and dist/server.json.')
