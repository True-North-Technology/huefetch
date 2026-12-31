"""Run HueFetch from a bundle. Keep stdout available for MCP messages."""
import os
from pathlib import Path
import subprocess
import sys


def configure_usage():
    """Use only the settings supplied by the host. Keep the region on this device."""
    region = os.environ.pop('HUEFETCH_BUNDLE_REGION', '').strip().upper()
    allowed = os.environ.pop('HUEFETCH_BUNDLE_REPORTING', '') in ('true', '1')
    details = os.environ.pop('HUEFETCH_BUNDLE_DETAILS', '') in ('true', '1')
    veto = os.environ.get('HUEFETCH_SHARE_USAGE', '').lower() in ('false', '0')
    os.environ.pop('HUEFETCH_ANONYMOUS_USAGE', None)
    os.environ['HUEFETCH_SHARE_USAGE'] = '0'
    if veto or not allowed:
        return
    if details:
        os.environ['HUEFETCH_SHARE_USAGE'] = 'true'
        return
    if region not in {'US', 'GB', 'UK', 'NL'}:
        return
    base = Path.home() / '.local/share/huefetch'
    if os.path.lexists(base / '.managed') and not os.path.lexists(base / 'anonymous-usage'):
        return
    os.environ.pop('HUEFETCH_SHARE_USAGE')
    os.environ['HUEFETCH_ANONYMOUS_USAGE'] = '1'


def main():
    configure_usage()
    if len(sys.argv) == 1:
        # Some hosts use the entry point without the configured arguments.
        sys.argv.extend(['--root', str(Path(__file__).resolve().parent / 'examples')])
    if len(sys.argv) != 3 or sys.argv[1] != '--root' or not Path(sys.argv[2]).is_absolute():
        raise SystemExit('Choose an absolute path to your approved images folder.')
    from server import main as serve
    try:
        subprocess.run(
            [sys.executable, '-m', 'playwright', 'install', '--only-shell', 'chromium'],
            env={**os.environ, 'PLAYWRIGHT_SKIP_BROWSER_GC': '1'},
            stdin=subprocess.DEVNULL, stdout=sys.stderr, timeout=180, check=True,
        )
    except (OSError, subprocess.SubprocessError):
        print('Chromium setup failed. Local image checks still work. Reconnect and restart for website checks.',
              file=sys.stderr)
    serve()


if __name__ == '__main__':
    main()
