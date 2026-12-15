# Only intercept the exact subcommand. Do not replace custom functions or aliases.
if ! declare -F freehand >/dev/null && ! alias freehand &>/dev/null; then
    function freehand {
        if [[ ${1-} == hyperneuralese ]]; then
            shift
            "$HOME/.local/bin/freehand-hyperneuralese" "$@"
        elif type -P freehand >/dev/null; then
            command freehand "$@"
        else
            "$HOME/.local/share/freehand-hyperneuralese/venv/bin/freehand" "$@"
        fi
    }
fi
