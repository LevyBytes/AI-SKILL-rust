# `cargo yank`: examples and exit status

## ENVIRONMENT

See [the reference](../../../cargo-reference/environment-variables/variables-cargo-reads.md) for
details on environment variables that Cargo reads.

## EXIT STATUS

* `0`: Cargo succeeded.
* `101`: Cargo failed to complete.

## EXAMPLES

1. Yank a crate from the index:

   ```
   cargo yank foo@1.0.7
   ```

## SEE ALSO

[cargo(1)](../../general-commands/cargo-description.md), [cargo-login(1)](../cargo-login-command.md), [cargo-publish(1)](../cargo-publish/cargo-publish-description.md)

Source: [`cargo-yank`](https://doc.rust-lang.org/1.100.1/cargo/commands/cargo-yank.html#environment).
