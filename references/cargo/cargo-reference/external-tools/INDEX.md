# External tools

- Open when a program needs a project's packages and dependency graph and should not parse `Cargo.toml` itself. [External tools: information about package structure from `cargo metadata`](package-structure-with-cargo-metadata.md).
- Open when parsing `--message-format=json` to collect errors, find the path of an executable or detect the end of a build. [JSON messages of a build: compiler, artifact and build-finished messages](json-messages-from-a-build.md).
- Open when a tool reads the linked libraries, `cfg` values, variables and `OUT_DIR` from `build-script-executed` lines. [Build script output as a JSON message](build-script-executed-message.md).
- Open when adding your own `cargo` command, and asking how it is found, which arguments it gets and how `cargo help` shows it. [Custom subcommands named `cargo-something`](custom-subcommands.md).
- Open when filtering these pages by name or keyword. [Topic catalog](topics.json).
