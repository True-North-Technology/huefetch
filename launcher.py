"""Run HueFetch from a bundle. Keep stdout available for MCP messages."""
import os
from pathlib import Path
import subprocess
import sys


def main():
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
