"""User-only Bash integration. No writes to standard Freehand or its store."""
import argparse
import os
from pathlib import Path
import shutil
import subprocess
import sys
import venv

SOURCE = Path(__file__).resolve().parent
HOME = Path.home()
ROOT = HOME / '.local/share/freehand-hyperneuralese'
COMMAND = HOME / '.local/bin/freehand-hyperneuralese'
RC = HOME / '.bashrc'
STAMP = ROOT / '.managed-v1'
HOOK = b'\n# Freehand Hyper Neuralese (managed)\n[[ ! -r "$HOME/.local/share/freehand-hyperneuralese/konsole.bash" ]] || source "$HOME/.local/share/freehand-hyperneuralese/konsole.bash"\n'


def patch_bash(remove=False):
    current = RC.read_bytes() if RC.exists() else b''
    if remove:
        if HOOK in current:
            RC.write_bytes(current.replace(HOOK, b''))
    elif HOOK not in current:
        if RC.exists():
            with (ROOT / 'bashrc.before').open('xb') as backup:
                backup.write(current)
        with RC.open('ab') as rc:
            rc.write(HOOK)


def install():
    if os.path.lexists(COMMAND) or os.path.lexists(ROOT):
        raise SystemExit('Existing launcher or installation found. Nothing overwritten.')
    ROOT.mkdir(parents=True)
    created = False
    try:
        venv.create(ROOT / 'venv', with_pip=True)
        python = ROOT / 'venv/bin/python'
        subprocess.run([python, '-Im', 'pip', 'install', '--disable-pip-version-check',
                        'freehand-ai==0.1.3'], check=True)
        resources = SOURCE / 'resources'
        for module in (SOURCE / 'adapter').glob('*.py'):
            shutil.copyfile(module, ROOT / module.name)
        for src, dest in [('konsole.bash', 'konsole.bash'), ('hn', 'bin/hn'),
                          ('AGENTS.md', 'profile/AGENTS.md'),
                          ('hyper-neuralese.md', 'profile/commands/hyper-neuralese.md'),
                          ('hntable.md', 'profile/commands/hntable.md')]:
            target = ROOT / dest
            target.parent.mkdir(parents=True, exist_ok=True)
            shutil.copyfile(resources / src, target)
        (ROOT / 'bin/hn').chmod(0o700)
        (ROOT / 'selected-icon').write_text('night:1\n')
        shutil.copyfile(SOURCE / 'LICENSE', ROOT / 'LICENSE')
        shutil.copytree(SOURCE / 'hn', ROOT / 'hn', ignore=shutil.ignore_patterns('__pycache__'))
        subprocess.run([python, '-IB', ROOT / 'launch.py', '--help'], check=True, stdout=subprocess.DEVNULL)
        COMMAND.parent.mkdir(parents=True, exist_ok=True)
        launcher = (resources / 'launcher').read_bytes()
        with COMMAND.open('xb') as out:
            created = True
            out.write(launcher)
        COMMAND.chmod(0o700)
        STAMP.write_bytes(launcher)
    except BaseException:
        if created:
            COMMAND.unlink(missing_ok=True)
        shutil.rmtree(ROOT)
        raise
    patch_bash()
    print('Open a fresh Bash tab and run: freehand hyperneuralese')
    print('Direct launcher:', COMMAND)


def uninstall():
    if ROOT.is_symlink() or not STAMP.is_file():
        raise SystemExit('Not installed by this installer. Nothing removed.')
    if COMMAND.exists() and COMMAND.read_bytes() != STAMP.read_bytes():
        raise SystemExit('Launcher modified. Back it up and move it before uninstalling.')
    saved = ROOT.with_name(ROOT.name + '.saved')
    if saved.exists():
        raise SystemExit(f'Move {saved} elsewhere before uninstalling.')
    patch_bash(remove=True)
    COMMAND.unlink(missing_ok=True)
    saved.mkdir()
    for name in ('profile', 'bashrc.before', 'selected-icon'):
        if (ROOT / name).exists():
            (ROOT / name).rename(saved / name)
    shutil.rmtree(ROOT)
    print('Removed. Open a new tab. Kept profile, selection and any Bash backup in', saved)


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--uninstall', action='store_true')
    args = parser.parse_args()
    if sys.version_info < (3, 10) or not sys.platform.startswith('linux') or os.geteuid() == 0:
        parser.error('Use Linux and Python 3.10+ as a normal user, without sudo.')
    os.umask(0o077)
    uninstall() if args.uninstall else install()
