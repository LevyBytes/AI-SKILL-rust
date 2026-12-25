# Cargo options for the lockfile, the network and the manifest: `--locked`, `--offline`, `--frozen`, `--manifest-path` and `--ignore-rust-version`

**`--manifest-path` *path***

Commands without this option: `cargo`, `help`, `info`, `init`, `install`, `new`, `search`, `uninstall`, `login`, `logout`, `owner`, `yank`, `report`, `report future-incompatibilities`.

Path to the `Cargo.toml` file. By default, Cargo searches for the
`Cargo.toml` file in the current directory or any parent directory.

**`--ignore-rust-version`**

Commands with this option: `bench`, `build`, `check`, `doc`, `fix`, `run`, `rustc`, `rustdoc`, `test`, `add`, `generate-lockfile`, `update`, `install`.

Ignore `rust-version` specification in packages.

**`--locked`**

Commands without this option: `locate-project`, `init`, `new`, `search`, `uninstall`, `login`, `logout`, `owner`, `yank`.

Asserts that the exact same dependencies and versions are used as when the
existing `Cargo.lock` file was originally generated. Cargo will exit with an
error when either of the following scenarios arises:

- The lock file is missing.
- Cargo attempted to change the lock file due to a different dependency resolution.

It may be used in environments where deterministic builds are desired,
such as in CI pipelines.

**`--offline`**

Commands without this option: `locate-project`, `init`, `new`, `search`, `uninstall`, `login`, `logout`, `owner`, `yank`.

Prevents Cargo from accessing the network for any reason. Without this
flag, Cargo will stop with an error if it needs to access the network and
the network is not available. With this flag, Cargo will attempt to
proceed without the network if possible.

Beware that this may result in different dependency resolution than online
mode. Cargo will restrict itself to crates that are downloaded locally, even
if there might be a newer version as indicated in the local copy of the index.
See the [cargo-fetch(1)](../build-commands/cargo-fetch-command.md) command to download dependencies before going
offline.

May also be specified with the `net.offline` [config value](../../cargo-reference/configuration/config-files-and-precedence.md).

**`--frozen`**

Commands without this option: `locate-project`, `init`, `new`, `search`, `uninstall`, `login`, `logout`, `owner`, `yank`.

Equivalent to specifying both `--locked` and `--offline`.

Source: [`cargo-build`](https://doc.rust-lang.org/1.100.1/cargo/commands/cargo-build.html#manifest-options).
