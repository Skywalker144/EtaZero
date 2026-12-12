"""Start the native workbench from this checkout."""
import argparse
from pathlib import Path
import subprocess

from etazero import ROOT
from .native_server import main as serve


def main():
    parser = argparse.ArgumentParser(add_help=False, allow_abbrev=False)
    parser.add_argument('--preview', action='store_true')
    parser.add_argument('--rebuild', action='store_true')
    parser.add_argument('--binary', type=Path)
    options, args = parser.parse_known_args()
    if '--help' in args or '-h' in args:
        print('--preview    Open Xiangqi with random evaluation, without weights.')
        print('--rebuild    Clean the default CUDA build before compiling.')
        return serve(args)
    if options.preview:
        if any(arg.split('=')[0] in ('--config', '--config-dir', '--model', '--models-dir', '--human-model')
               for arg in args):
            parser.error('--preview selects its own model and configuration')
        args.extend(['--model', '/dev/null', '--config-dir', 'configs/az_xiangqi'])
    if options.binary is not None:
        if options.rebuild:
            parser.error('--rebuild cannot be combined with --binary')
        args.extend(['--binary', str(options.binary)])
    else:
        if options.rebuild and (ROOT / 'build/CMakeCache.txt').is_file():
            subprocess.run(['cmake', '--build', 'build', '--target', 'clean'], check=True)
        subprocess.run(['bash', 'scripts/build.sh'], check=True)
    serve(args)


if __name__ == '__main__':
    main()
