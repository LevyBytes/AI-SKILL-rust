# `cargo fix`: examples and exit status

## ENVIRONMENT

See [the reference](../../../cargo-reference/environment-variables/variables-cargo-reads.md) for
details on environment variables that Cargo reads.

## EXIT STATUS

* `0`: Cargo succeeded.
* `101`: Cargo failed to complete.

## EXAMPLES

1. Apply compiler suggestions to the local package:

   ```
   cargo fix
   ```

2. Update a package to prepare it for the next edition:

   ```
   cargo fix --edition
   ```

3. Apply suggested idioms for the current edition:

   ```
   cargo fix --edition-idioms
   ```

## SEE ALSO

[cargo(1)](../../general-commands/cargo-description.md), [cargo-check(1)](../cargo-check/cargo-check-description.md)

Source: [`cargo-fix`](https://doc.rust-lang.org/1.100.1/cargo/commands/cargo-fix.html#environment).
