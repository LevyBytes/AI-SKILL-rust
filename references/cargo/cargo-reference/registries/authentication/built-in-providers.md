# Built-in providers: `cargo:token`, `cargo:wincred`, `cargo:macos-keychain`, `cargo:libsecret` and `cargo:token-from-stdout`

Cargo includes several built-in credential providers. The available built-in providers
may change in future Cargo releases (though there are currently no plans to do so).

## `cargo:token`

Uses Cargo's [credentials](../../configuration/network-and-registries/credentials-file.md) file to store tokens unencrypted in plain text.
When retrieving tokens, checks the `CARGO_REGISTRIES_<NAME>_TOKEN` environment variable.
If this credential provider is not listed, then the `*_TOKEN` environment variables will not work.

## `cargo:wincred`

Uses the Windows Credential Manager to store tokens.

The credentials are stored as `cargo-registry:<index-url>` in the Credential Manager
under "Windows Credentials".

## `cargo:macos-keychain`

Uses the macOS Keychain to store tokens.

The Keychain Access app can be used to view stored tokens.

## `cargo:libsecret`

Uses [libsecret](https://wiki.gnome.org/Projects/Libsecret) to store tokens.

Any password manager with libsecret support can be used to view stored tokens.
The following are a few examples (non-exhaustive):

- [GNOME Keyring](https://wiki.gnome.org/Projects/GnomeKeyring)
- [KDE Wallet Manager](https://apps.kde.org/kwalletmanager5/) (since KDE Frameworks 5.97.0)
- [KeePassXC](https://keepassxc.org/) (since 2.5.0)

## `cargo:token-from-stdout <command> <args>`

Launch a subprocess that returns a token on stdout. Newlines will be trimmed.

* The process inherits the user's stdin and stderr.
* It should exit 0 on success, and nonzero on error.
* [`cargo login`](../../../cargo-commands/publishing-commands/cargo-login-command.md) and [`cargo logout`](../../../cargo-commands/publishing-commands/cargo-logout-command.md) are not supported and return an error if used.

The following environment variables will be provided to the executed command:

* `CARGO` --- Path to the `cargo` binary executing the command.
* `CARGO_REGISTRY_INDEX_URL` --- The URL of the registry index.
* `CARGO_REGISTRY_NAME_OPT` --- Optional name of the registry. Should not be used as a lookup key.

Arguments will be passed on to the subcommand.

Source: [`registry-authentication`](https://doc.rust-lang.org/1.100.1/cargo/reference/registry-authentication.html#built-in-providers).
