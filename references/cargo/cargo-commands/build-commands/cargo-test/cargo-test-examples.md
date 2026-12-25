# `cargo test`: examples and exit status

## ENVIRONMENT

See [the reference](../../../cargo-reference/environment-variables/variables-cargo-reads.md) for
details on environment variables that Cargo reads.

## EXIT STATUS

* `0`: Cargo succeeded.
* `101`: Cargo failed to complete.

## EXAMPLES

1. Execute all the unit and integration tests of the current package:

   ```
   cargo test
   ```

2. Run only tests whose names match against a filter string:

   ```
   cargo test name_filter
   ```

3. Run only a specific test within a specific integration test:

   ```
   cargo test --test int_test_name -- modname::test_name
   ```

## SEE ALSO

[cargo(1)](../../general-commands/cargo-description.md), [cargo-bench(1)](../cargo-bench/cargo-bench-description.md), [types of tests](../../../cargo-reference/the-manifest-format/cargo-targets/tests.md), [how to write tests](../../../../compiler/tests/test-harness-and-attributes.md)

Source: [`cargo-test`](https://doc.rust-lang.org/1.100.1/cargo/commands/cargo-test.html#environment).
