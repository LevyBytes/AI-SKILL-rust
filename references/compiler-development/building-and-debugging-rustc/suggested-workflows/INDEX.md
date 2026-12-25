# Suggested workflows

- Open when refactoring and wanting quick feedback from `./x check` before a full build and test run. [Suggested workflows: check, check, and check again](checking-continuously-with-x-check.md).
- Open when CI keeps failing on `tidy` and the check should run automatically before each push. [Installing a pre-push hook that runs tidy](installing-a-pre-push-hook.md).
- Open when switching between several bootstrap configurations or sharing settings among them, and which file overrides which. [Config extensions: `include` in `bootstrap.toml`](config-extensions.md).
- Open when `rust-analyzer` checks too much of the compiler tree, blocks command-line builds or needs a stage 1 compiler for `library`. [Configuring `rust-analyzer` for `rustc`: check commands and build directory](rust-analyzer-for-rustc.md).
- Open when one of these editors needs the recommended project settings for the compiler tree. [`./x setup editor`: Visual Studio Code, Emacs, Helix and Zed](x-setup-editor-vscode-emacs-helix-zed.md).
- Open when setting up `rust-analyzer` for the compiler tree in Neovim. [Neovim: `neoconf.nvim`, `coc.nvim` or a custom LSP script](neovim.md).
- Open when `cargo fmt` or another cargo tool fails in the `rust` checkout because it needs a nightly toolchain. [Configuring `rustup` to use nightly in the compiler tree](rustup-override-to-nightly.md).
- Open when working only on the library or tools and wanting to skip building the compiler. [Faster builds with CI-rustc: `download-rustc`](download-rustc-from-ci.md).
- Open when small compiler edits keep forcing a rebuild of the standard library, and the risk of a stale one is acceptable. [Faster rebuilds with `--keep-stage-std`](keep-stage-std.md).
- Open when repeated builds or test runs should reuse earlier work through `--incremental` or `rust.incremental`, at the cost of disk space. [Using incremental compilation for `rustc` builds](incremental-compilation-of-rustc.md).
- Open when rebuilds of one compiler crate are slow and its `opt-level` can drop without slowing the tests. [Fine-tuning optimizations per compiler crate](fine-tuning-optimizations.md).
- Open when switching branches keeps overwriting the compiler's build and incremental cache. [Working on multiple branches at the same time with `git worktree`](git-worktrees-for-several-branches.md).
- Open when building the compiler on NixOS or from a flake, shell or direnv environment. [Working with Nix: `nix-dev-shell` and `patch-binaries-for-nix`](working-with-nix.md).
- Open when Bash, Zsh, Fish or PowerShell should complete bootstrap subcommands and flags. [Shell completions for `./x`](shell-completions-for-x.md).
- Open when filtering these pages by name or keyword. [Topic catalog](topics.json).
