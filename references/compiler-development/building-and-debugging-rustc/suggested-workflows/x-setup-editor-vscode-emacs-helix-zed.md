# `./x setup editor`: Visual Studio Code, Emacs, Helix and Zed

## Visual Studio Code

Selecting `vscode` in `./x setup editor` will prompt you to create a
`.vscode/settings.json` file which will configure Visual Studio code.
The recommended `rust-analyzer` settings live at [`src/etc/rust_analyzer_settings.json`](https://github.com/rust-lang/rust/blob/HEAD/src/etc/rust_analyzer_settings.json).

If running `./x check` on save is inconvenient, in VS Code you can use a [Build Task](https://code.visualstudio.com/docs/editor/tasks) instead:

```JSON
// .vscode/tasks.json
{
    "version": "2.0.0",
    "tasks": [
        {
            "label": "./x check",
            "command": "./x check",
            "type": "shell",
            "problemMatcher": "$rustc",
            "presentation": { "clear": true },
            "group": { "kind": "build", "isDefault": true }
        }
    ]
}
```

## Emacs

Emacs provides support for rust-analyzer with project-local configuration
through [Eglot](https://www.gnu.org/software/emacs/manual/html_node/eglot/).
Steps for setting up Eglot with rust-analyzer can be [found
here](https://rust-analyzer.github.io/manual.html#eglot).
Having set up Emacs & Eglot for Rust development in general,
you can run `./x setup editor` and select `emacs`,
which will prompt you to create `.dir-locals.el` with the recommended configuration for Eglot.
The recommended settings live at [`src/etc/rust_analyzer_eglot.el`](https://github.com/rust-lang/rust/blob/HEAD/src/etc/rust_analyzer_eglot.el).
For more information on project-specific Eglot configuration, consult [the
manual](https://www.gnu.org/software/emacs/manual/html_node/eglot/Project_002dspecific-configuration.html).

## Helix

Helix comes with built-in LSP and rust-analyzer support.
It can be configured through `languages.toml`,
as described [here](https://docs.helix-editor.com/languages.html).
You can run `./x setup editor` and select `helix`,
which will prompt you to create `languages.toml` with the recommended configuration for Helix.
The recommended settings live at [`src/etc/rust_analyzer_helix.toml`](https://github.com/rust-lang/rust/blob/HEAD/src/etc/rust_analyzer_helix.toml).

## Zed

Zed comes with built-in LSP and rust-analyzer support.
It can be configured through `.zed/settings.json`,
as described [here](https://zed.dev/docs/configuring-languages).
Selecting `zed` in `./x setup editor` will prompt you to create a `.zed/settings.json`
file which will configure Zed with the recommended configuration.
The recommended `rust-analyzer` settings live at [`src/etc/rust_analyzer_zed.json`](https://github.com/rust-lang/rust/blob/HEAD/src/etc/rust_analyzer_zed.json).

Source: [`suggested`](https://github.com/rust-lang/rust/blob/1.100.1/src/doc/rustc-dev-guide/src/building/suggested.md#visual-studio-code).
