# Cargo options that choose a registry: `--registry` and `--index`

**`--registry` *registry***

Commands with this option: `add`, `info`, `install`, `search`, `login`, `logout`, `owner`, `yank`.

Name of the registry to use. Registry names are defined in [Cargo config
files](../../cargo-reference/configuration/config-files-and-precedence.md). If not specified, the default registry is used,
which is defined by the `registry.default` config key which defaults to
`crates-io`.

**`--index` *index***

Commands with this option: `info`, `install`, `search`, `owner`, `package`, `publish`, `yank`.

The URL of the registry index to use.

Source: [`cargo-add`](https://doc.rust-lang.org/1.100.1/cargo/commands/cargo-add.html).
