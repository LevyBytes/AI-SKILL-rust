# `cargo yank`: options `--version`, `--undo` and `--token`

## Yank Options

**`--vers` *version***, **`--version` *version***

The version to yank or un-yank.

**`--undo`**

Undo a yank, putting a version back into the index.

**`--token` *token***

API token to use when authenticating. This overrides the token stored in
the credentials file (which is created by [cargo-login(1)](../cargo-login-command.md)).

[Cargo config](../../../cargo-reference/configuration/config-files-and-precedence.md) environment variables can be
used to override the tokens stored in the credentials file. The token for
crates.io may be specified with the `CARGO_REGISTRY_TOKEN` environment
variable. Tokens for other registries may be specified with environment
variables of the form `CARGO_REGISTRIES_NAME_TOKEN` where `NAME` is the name
of the registry in all capital letters.

Source: [`cargo-yank`](https://doc.rust-lang.org/1.100.1/cargo/commands/cargo-yank.html#options).
