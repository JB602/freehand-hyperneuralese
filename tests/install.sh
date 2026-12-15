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
python3 install.py
if python3 install.py; then exit 1; fi
source "$HOME/.bashrc"
freehand hyperneuralese --help | grep -F 'Hyper Neuralese'
freehand hyperneuralese -p /hn | grep -F '/hnfix'
freehand hyperneuralese hn --help | grep group
freehand hyperneuralese dots --night > "$tmp/night"
test "$(wc -l < "$tmp/night")" = 18
mkdir "$tmp/plain"
printf '#!/bin/bash\nprintf "plain:%%s:%%s" "$1" "$2"\n' > "$tmp/plain/freehand"
chmod +x "$tmp/plain/freehand"
export PATH="$tmp/plain:$PATH"
test "$(freehand -p 'hello world')" = 'plain:-p:hello world'
root="$HOME/.local/share/freehand-hyperneuralese"
test -f "$root/profile/commands/hyper-neuralese.md"
freehand hyperneuralese icons --set 2
freehand hyperneuralese icons --reset
(cd bench/fixtures/stream/project && echo 'Fix the line reader' | freehand hyperneuralese hn brief --run -- stream | grep -q 'stream/')
(cd "$tmp" && printf 'store,price,qty\nA,1.005,1\nA,2.50,2\n' > ledger.csv &&
 freehand hyperneuralese hn group ledger.csv store report.csv --sum 'total=price*qty' --round 2 half-even --verify && grep -q '6.00' report.csv)
test "$(cat "$root/selected-icon")" = 'night:1'
"$root/venv/bin/python" -m unittest discover -s tests -q
python3 install.py --uninstall
cmp "$HOME/.bashrc" "$tmp/before"
test ! -e "$root"
test ! -e "$HOME/.local/bin/freehand-hyperneuralese"
test -f "$root.saved/profile/AGENTS.md"
echo 'Install, dispatch, preview and uninstall passed.'
