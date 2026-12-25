# Environment variables Cargo sets for `cargo test`

Cargo sets several environment variables when tests are run.
You can retrieve the values when the tests are run:

```rust,ignore
use std::env;
let out_dir = env::var("CARGO_BIN_EXE_foo").unwrap();
```

* `CARGO_BIN_EXE_<name>` --- The absolute path to a binary target's executable.
  This is only set when running an [integration test](../the-manifest-format/cargo-targets/tests.md#integration-tests) or benchmark.
  The `<name>` is the name of the binary target, exactly as-is. For
  example, `CARGO_BIN_EXE_my-program` for a binary named `my-program`.
  Binaries are automatically built when the test is built, unless the binary
  has required features that are not enabled.

Source: [`environment-variables`](https://doc.rust-lang.org/1.100.1/cargo/reference/environment-variables.html#environment-variables-cargo-sets-for-cargo-test).
