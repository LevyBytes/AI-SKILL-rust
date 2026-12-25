# `cargo install`: examples and exit status

## ENVIRONMENT

See [the reference](../../cargo-reference/environment-variables/variables-cargo-reads.md) for
details on environment variables that Cargo reads.

## EXIT STATUS

* `0`: Cargo succeeded.
* `101`: Cargo failed to complete.

## EXAMPLES

1. Install or upgrade a package from crates.io:

   ```
   cargo install ripgrep
   ```

2. Install or reinstall the package in the current directory:

   ```
   cargo install --path .
   ```

3. View the list of installed packages:

   ```
   cargo install --list
   ```

## SEE ALSO

[cargo(1)](../general-commands/cargo-description.md), [cargo-uninstall(1)](cargo-uninstall-command.md), [cargo-search(1)](cargo-search-command.md), [cargo-publish(1)](../publishing-commands/cargo-publish/cargo-publish-description.md)

Source: [`cargo-install`](https://doc.rust-lang.org/1.100.1/cargo/commands/cargo-install.html#environment).
