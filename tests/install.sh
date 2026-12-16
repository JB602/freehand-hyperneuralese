#!/bin/bash
set -euo pipefail
cd "$(dirname "$0")/.."
tmp=$(mktemp -d)
trap 'rm -rf "$tmp"' EXIT
export HOME="$tmp/new user"
unset FREEHAND_HOME PYTHONPATH HN_SCOPE
mkdir -p "$HOME"
printf '# existing Bash config' > "$HOME/.bashrc"
cp "$HOME/.bashrc" "$tmp/before"
mkdir "$tmp/plain"
printf '#!/bin/bash\nprintf "plain:%%s:%%s" "$1" "$2"\n' > "$tmp/plain/freehand"
chmod +x "$tmp/plain/freehand"
# A fresh user has no local bin on PATH; do not inherit a developer's install.
export PATH="$tmp/plain:$(dirname "$(command -v python3)"):/usr/bin:/bin"
ln -s freehand "$tmp/plain/hyperhand"
if python3 install.py; then exit 1; fi
test -L "$tmp/plain/hyperhand"
rm "$tmp/plain/hyperhand"
python3 install.py
if python3 install.py; then exit 1; fi
# Works before sourcing anything, even in a non-interactive shell.
PATH="$HOME/.local/bin:$PATH" /bin/sh -c 'hyperhand --hn-help' | grep -F 'hyperhand hn --help'
source "$HOME/.bashrc"
source "$HOME/.bashrc"
test "$(type -t hyperhand)" = file
test "$(type -t freehand)" = file
freehand-hyperneuralese --hn-help | grep -F 'Hyper Neuralese'
hyperhand login --help >/dev/null
hyperhand --help | grep -F 'Hyper Neuralese'
hyperhand -p /hn | grep -F '/hnfix'
hyperhand hn --help | grep group
hyperhand dots --night > "$tmp/night"
test "$(wc -l < "$tmp/night")" = 18
test "$(freehand -p 'hello world')" = 'plain:-p:hello world'
root="$HOME/.local/share/freehand-hyperneuralese"
test -f "$root/profile/commands/hyper-neuralese.md"
hyperhand icons --set 2
cp "$root/selected-icon" "$tmp/selection"
# Simulate an existing installation with only the original long executable.
rm "$HOME/.local/bin/hyperhand"
sed -i 's/hyperhand hn/freehand hyperneuralese hn/' "$root/launch.py"
printf 'keep me' > "$root/profile/test-session"
python3 install.py --upgrade
python3 install.py --upgrade
cmp "$root/selected-icon" "$tmp/selection"
test "$(cat "$root/profile/test-session")" = 'keep me'
hyperhand --hn-help | grep -F 'hyperhand hn --help'

hyperhand icons --reset
(cd bench/fixtures/stream/project && echo 'Fix the line reader' | hyperhand hn brief --run -- stream | grep -q 'stream/')
(cd "$tmp" && printf 'store,price,qty\nA,1.005,1\nA,2.50,2\n' > ledger.csv &&
 hyperhand hn group ledger.csv store report.csv --sum 'total=price*qty' --round 2 half-even --verify && grep -q '6.00' report.csv)
test "$(cat "$root/selected-icon")" = 'night:1'
"$root/venv/bin/python" -m unittest discover -s tests -q
python3 install.py --uninstall
cmp "$HOME/.bashrc" "$tmp/before"
test ! -e "$root"
test ! -e "$HOME/.local/bin/freehand-hyperneuralese"
test ! -L "$HOME/.local/bin/hyperhand"
test -f "$root.saved/profile/AGENTS.md"
echo 'Install, dispatch, preview and uninstall passed.'
