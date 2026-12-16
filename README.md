# Freehand Hyper Neuralese

<img align="right" src="assets/night.gif" width="212" alt="Night 01: a jointed dot-art hand holds a rotating turquoise globe with a violet orbit and gold satellite">

**`hyperhand`** opens Freehand with a rotating dot-art globe, compact startup instructions and local tools for tables and Python repairs. Your existing **`freehand`** command still opens ordinary Freehand.

[Interactive website](https://theabsoluteinterface.github.io/freehand-hyperneuralese/) · [Install](#install) · [Commands](#commands) · [Uninstall](#uninstall) · [♥ Sponsor the project](https://github.com/sponsors/TheAbsoluteInterface)

In small [upstream Freehand trials](#what-was-measured), the local workflows used **36.6% fewer total tokens on grouped tables** and **27.1% fewer on Python repairs** than the v1.1 command. Results vary. The animation runs locally, without a model call.

<br clear="right">

## Install

**Linux · Bash (including KDE Konsole) · Git · Python 3.10+ with `venv` and pip.** Run as your normal user, without `sudo`. On Debian/Ubuntu, the Python package for creating environments is `python3-venv`.

```bash
git clone https://github.com/TheAbsoluteInterface/freehand-hyperneuralese.git
cd freehand-hyperneuralese
python3 install.py
```

**Launch Hyper Neuralese with one word** from any project directory:

```bash
hyperhand
```

First time using Freehand? Run `hyperhand login` once. It runs the bundled Freehand sign-in, shared with ordinary Freehand. Provider fees and subscription limits apply. This is an independent add-on, not an official Microsoft release.

**Command not found?** Open a new Bash tab or use `~/.local/bin/hyperhand` immediately. For other shells, add `~/.local/bin` to your `PATH`. This is an executable, not an alias. Use the single word above: a second word after `freehand` can be sent to the model as your first prompt.

### Upgrade an existing install

Close **all Hyperhand instances** first, including sessions in other terminals, background web/ACP processes and local tools. Run the upgrade from a normal terminal, **not from inside Hyperhand**. From your checkout:

```bash
git pull --ff-only && python3 install.py --upgrade
```

The installer stages the maintainer-approved **Freehand 0.1.5 and matching Hyperhand adapter**, verifies them, then switches the active software pair. It requires internet when preparing a new environment. It does not fetch upstream code itself or install arbitrary newer Freehand releases. Your profile, sessions, settings, project trust, custom profile instructions and icon stay in place; ordinary Freehand and its sign-in store are not upgraded or replaced.

Verify the result, then start Hyperhand:

```bash
hyperhand --version              # expected: freehand 0.1.5
python3 install.py --status      # active software, fallback and snapshot locations
hyperhand
```

A repeated upgrade of the same software is a verified no-op. The previous `freehand-hyperneuralese` command still works. Modified launchers and name conflicts are refused instead of overwritten. Do not update the private environment with pip or use ordinary `freehand update` to update Hyperhand: dependency and adapter changes must stay coordinated.

#### Recovery and downgrade limits

A successful upgrade retains **one previous software pair** and a private pre-upgrade profile/icon snapshot under `~/.local/share/freehand-hyperneuralese/recovery/`. The next successful software upgrade replaces that fallback and snapshot; copy any backup you want to retain elsewhere. Preparation failures leave the active software unchanged. Activation errors restore the previous bootstrap files; a partially prepared, inactive environment can be retried.

**Software rollback is not data rollback.** Freehand controls session/settings formats. The installer does not migrate or restore them. Synthetic 0.1.3 sessions are tested loading and saving with 0.1.5, including a limited reverse-load check, but that does not guarantee older Freehand can read all newer data.

If you need to revert, close all instances, make a separate backup of the **current** profile, inspect `--status`, and explicitly acknowledge the risk:

```bash
python3 install.py --rollback --acknowledge-data-risk
hyperhand --version
```

This switches software only; it never restores the snapshot or deletes newer session work. An older fallback can also lack security fixes present in the newer release. Do not resume sessions that the fallback version cannot safely read. If data restoration is necessary, first preserve newer work, then restore only the required files from the snapshot manually. A fresh install has no fallback. To reapply this checkout's approved pair after rollback, run `--upgrade` again. See [testing and implementation details](tests/README.md).

**Try the animation without signing in:**

```bash
hyperhand dots --night
```

Press **1–5** to compare grips, **Space** to pause, **+ / −** to change speed, **R** to reverse or **Q** to exit. Previewing does not change your preset. The welcome screen uses **Night 01** and stops spinning when a conversation starts. For best results use a UTF-8 font with Braille glyphs and a window at least 80 × 26 cells.

## Commands

Chat normally. The [compact instruction](resources/AGENTS.md) loads automatically in Hyper mode only. It asks for focused reads, local computation and short reports without skipping warnings or verification.

| In a Hyper session | What it does |
|---|---|
| `/hn` | Show local help. |
| `/hntable TASK` | Explicitly suggest the exact grouped-sum tool for your task. |
| `/hnfix src` | Run trusted Python unittest discovery after approval. Review the selected source, README and failures before deciding whether to send them. Replace `src` with your package path. |
| `/hyper-neuralese` | Invoke the short instruction explicitly. Normally unnecessary. |
| `/usage` · `/resume` | Use Freehand's usage and conversation controls. |

**Example prompt:** `Write totals for sales.csv grouped by store to totals.csv. Sum price times quantity. Verify the file and round to two decimals half-even.` Clear requests like this get a short `hn group` hint. This doesn't run a tool by itself. Unrelated prompts get no routing hint.

**Prefer no model call?** Run the computation directly in Bash:

```bash
hyperhand hn group sales.csv store totals.csv \
  --sum 'total=price*quantity' --round 2 half-even --verify
```

This checks the saved file against a separate rational recomputation. Use `hyperhand hn --help` for the full local toolkit: schema inspection, strict joins, change-aware scans, targeted edits, failure summaries, stored evidence, reusable checks and token counters. [Engine reference](https://github.com/TheAbsoluteInterface/hyper-neuralese/blob/757906d/V2.md) — prefix shell examples that start with `hn` with `hyperhand `.

| In Bash | Effect |
|---|---|
| `hyperhand -c` | Continue your most recent Hyper session for this directory. |
| `hyperhand icons` | Browse static designs. |
| `hyperhand icons --set 2` | Choose a non-animated startup icon. |
| `hyperhand icons --reset` | Restore the animated Night 01 preset. |

## How it fits into your system

- [Installer](install.py): creates `~/.local/share/freehand-hyperneuralese/` with versioned private software environments pinned to [Freehand 0.1.5](https://pypi.org/project/freehand-ai/0.1.5/). `~/.local/bin/hyperhand` links to `~/.local/bin/freehand-hyperneuralese`. The launcher uses Python 3.10+ on your `PATH` for its standard-library dispatcher; each release has its own venv. Requires internet to install. No system Python packages or original Freehand files are replaced.
- [Bash PATH setup](resources/konsole.bash): if `~/.local/bin` isn't on `PATH`, the installer backs up an existing `.bashrc` and adds a marked source line. This only adds the directory to `PATH`; it never wraps `freehand`. Scripts and other shells can use the executable directly.
- [Adapter](adapter/launch.py): patches only the child process. The `profile/` directory holds separate history, settings and project trust. Freehand's own sign-in store (`$FREEHAND_HOME` or `~/.freehand`) handles normal credential refresh. No credentials are bundled. Use `hyperhand login` or `hyperhand logout` to manage the shared account.
- **Trusted projects only:** tests run with your user permissions, not in a sandbox. `/hnfix` requires confirmation to run and again to share. Check the preview for private material. The local engine can save evidence under `~/.hn-evidence`; `hyperhand hn clear` clears the current workspace and scope.

**Installing with an AI assistant?** Ask it to inspect `install.py`, check prerequisites, ask before changing Bash startup, run the three install commands, then verify `~/.local/bin/hyperhand --hn-help`. No login, keys or model call needed to check installation. Do not force an overwrite.

## Uninstall

From this checkout:

```bash
python3 install.py --uninstall
```

Open a new tab. This removes the managed launchers, environment and any managed Bash hook. The profile, icon selection, recovery snapshots and any original Bash backup are kept in `~/.local/share/freehand-hyperneuralese.saved/`. Move an older `.saved` directory aside first. Other Bash edits, ordinary Freehand and any local engine evidence are left alone.

## What was measured

These are separate results from [Hyper Neuralese](https://github.com/TheAbsoluteInterface/hyper-neuralese/tree/757906d), **not** fresh measurements of this wrapper or its Freehand 0.1.5 integration. Percentages don't stack or predict plan usage.

| Experiment | Compared with | Total tokens | Change |
|---|---|---:|---:|
| [Compact instructions, 4 pairs](https://github.com/TheAbsoluteInterface/hyper-neuralese/blob/757906d/bench/README.md) | Plain Freehand | 94,695 → 42,465 | −55.2% |
| [Table verification, 4 pairs](https://github.com/TheAbsoluteInterface/hyper-neuralese/blob/757906d/bench/v2/README.md) | v1.1 command | 17,046 → 10,803 | −36.6% |
| [Python repairs, 6 pairs](https://github.com/TheAbsoluteInterface/hyper-neuralese/blob/757906d/bench/v2/repairs.md) | v1.1 command | 41,498 → 30,248 | −27.1% |

The repair workflow used **18.1% more output tokens** and took **8.5% longer**. Cache and pricing differences can reverse the cost benefit. Replay the included counters with `python3 -m bench.v2.score`.

## Development

Use the [isolated Docker test setup](tests/README.md) to protect an active installation. It checks fresh installation, actual 0.1.3 → 0.1.5 upgrades, failure recovery, persistence and software rollback, plus the offline engine/adapter suite. CI runs Python 3.10, 3.12 and 3.14. No provider account is required. Documentation and version declarations must be updated with each approved Freehand release. Regenerate the preview with `python3 assets/render.py` (optional Pillow dependency).

The `hn/` engine, benchmark fixtures and engine tests come from [Hyper Neuralese 757906d](https://github.com/TheAbsoluteInterface/hyper-neuralese/commit/757906d). [MIT license](LICENSE). Freehand is installed separately from PyPI and retains its own license.
