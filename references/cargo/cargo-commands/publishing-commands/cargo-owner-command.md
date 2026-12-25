# `cargo owner` command with `--add`, `--remove`, `--list` and `--token`

## NAME

cargo-owner --- Manage the owners of a crate on the registry

## SYNOPSIS

`cargo owner` [_options_] `--add` _login_ [_crate_]\
`cargo owner` [_options_] `--remove` _login_ [_crate_]\
`cargo owner` [_options_] `--list` [_crate_]

## DESCRIPTION

This command will modify the owners for a crate on the registry. Owners of a
crate can upload new versions and yank old versions. Non-team owners can also
modify the set of owners, so take care!

This command requires you to be authenticated with either the `--token` option
or using [cargo-login(1)](cargo-login-command.md).

If the crate name is not specified, it will use the package name from the
current directory.

See [the reference](../../cargo-guide/publishing-on-crates-io/yanking-versions-and-managing-owners.md#cargo-owner) for more
information about owners and publishing.

## Owner Options

**`-a`**, **`--add` *login*…**

Invite the given user or team as an owner.

**`-r`**, **`--remove` *login*…**

Remove the given user or team as an owner.

**`-l`**, **`--list`**

List owners of a crate.

**`--token` *token***

API token to use when authenticating. This overrides the token stored in
the credentials file (which is created by [cargo-login(1)](cargo-login-command.md)).

[Cargo config](../../cargo-reference/configuration/config-files-and-precedence.md) environment variables can be
used to override the tokens stored in the credentials file. The token for
crates.io may be specified with the `CARGO_REGISTRY_TOKEN` environment
variable. Tokens for other registries may be specified with environment
variables of the form `CARGO_REGISTRIES_NAME_TOKEN` where `NAME` is the name
of the registry in all capital letters.

## ENVIRONMENT

See [the reference](../../cargo-reference/environment-variables/variables-cargo-reads.md) for
details on environment variables that Cargo reads.

## EXIT STATUS

* `0`: Cargo succeeded.
* `101`: Cargo failed to complete.

## EXAMPLES

1. List owners of a package:

   ```
   cargo owner --list foo
   ```

2. Invite an owner to a package:

   ```
   cargo owner --add username foo
   ```

3. Remove an owner from a package:

   ```
   cargo owner --remove username foo
   ```

## SEE ALSO

[cargo(1)](../general-commands/cargo-description.md), [cargo-login(1)](cargo-login-command.md), [cargo-publish(1)](cargo-publish/cargo-publish-description.md)

Source: [`cargo-owner`](https://doc.rust-lang.org/1.100.1/cargo/commands/cargo-owner.html).
