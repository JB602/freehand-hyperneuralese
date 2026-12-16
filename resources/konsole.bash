# Only expose user executables. Never redefine or intercept freehand.
case ":${PATH-}:" in
    *":$HOME/.local/bin:"*) ;;
    *) export PATH="${PATH:+$PATH:}$HOME/.local/bin" ;;
esac
