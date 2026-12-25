# `cargo dev`: Clippy's own development commands

Clippy has some dev tools to make working on Clippy more convenient. These tools
can be accessed through the `cargo dev` command. Available tools are listed
below. To get more information about these commands, just call them with
`--help`.

```bash
# formats the whole Clippy codebase and all tests
cargo dev fmt
# register or update lint names/groups/...
cargo dev update_lints
# create a new lint and register it
cargo dev new_lint
# deprecate a lint and attempt to remove code relating to it
cargo dev deprecate
# automatically formatting all code before each commit
cargo dev setup git-hook
# (experimental) Setup Clippy to work with RustRover
cargo dev setup intellij
# runs the `dogfood` tests
cargo dev dogfood
```

More about [intellij](https://github.com/rust-lang/rust-clippy/blob/master/CONTRIBUTING.md#rustrover) command usage and reasons.

Source: [`basics`](https://doc.rust-lang.org/1.100.1/clippy/development/basics.html#cargo-dev).
