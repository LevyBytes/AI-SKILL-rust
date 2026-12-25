# Working on the Clippy repository

- Open when cloning a fork for the first time or rebasing an old checkout on upstream. [Getting Clippy's code, and what the basics cover](get-the-code.md).
- Open when running only the UI or dogfood tests, or updating reference files with `cargo bless`. [Building and testing Clippy](building-and-testing.md).
- Open when formatting the code base, creating or deprecating a lint, or setting up a git hook or IDE. [`cargo dev`: Clippy's own development commands](cargo-dev-commands.md).
- Open when a new lint should be audited for false positives on a fixed set of published code. [`cargo lintcheck`: trying a lint on real crates](lintcheck.md).
- Open when a branch is about to be submitted and may contain merges from upstream. [Pull request policies: no merge commits, and LLM use](opening-a-pull-request.md).
- Open when a review or issue mentions UB, FP, FN, ICE, AST, MIR, HIR or TCX. [Abbreviations used in Clippy development](common-abbreviations.md).
- Open when a locally changed build should run on other projects through `cargo +clippy clippy`, or be removed again. [Installing Clippy from source as a toolchain](install-from-source.md).
- Open when filtering these pages by name or keyword. [Topic catalog](topics.json).
