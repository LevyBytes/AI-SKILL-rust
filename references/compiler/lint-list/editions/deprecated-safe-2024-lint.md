# `deprecated_safe_2024` lint (allowed by default)

The `deprecated_safe_2024` lint detects unsafe functions being used as
safe functions.

## Example

```rust,edition2021,compile_fail
#![deny(deprecated_safe)]
// edition 2021
use std::env;
fn enable_backtrace() {
    env::set_var("RUST_BACKTRACE", "1");
}
```

This will produce:

```text
error: call to deprecated safe function `std::env::set_var` is unsafe and requires unsafe block
 --> lint_example.rs:6:5
  |
6 |     env::set_var("RUST_BACKTRACE", "1");
  |     ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^ call to unsafe function
  |
  = warning: this is accepted in the current edition (Rust 2021) but is a hard error in Rust 2024!
  = note: for more information, see <https://doc.rust-lang.org/edition-guide/rust-2024/newly-unsafe-functions.html>
note: the lint level is defined here
 --> lint_example.rs:1:9
  |
1 | #![deny(deprecated_safe)]
  |         ^^^^^^^^^^^^^^^
  = note: `#[deny(deprecated_safe_2024)]` implied by `#[deny(deprecated_safe)]`
help: you can wrap the call in an `unsafe` block if you can guarantee that the environment access only happens in single-threaded code
  |
6 +     // FIXME: Audit that the environment access only happens in single-threaded code.
7 ~     unsafe { env::set_var("RUST_BACKTRACE", "1") };
  |
```

## Explanation

Rust [editions](../../../editions/about-the-edition-guide.md) allow the language to evolve without breaking backward
compatibility. This lint catches code that uses `unsafe` functions that
were declared as safe (non-`unsafe`) in editions prior to Rust 2024. If
you switch the compiler to Rust 2024 without updating the code, then it
will fail to compile if you are using a function previously marked as
safe.

You can audit the code to see if it suffices the preconditions of the
`unsafe` code, and if it does, you can wrap it in an `unsafe` block. If
you can't fulfill the preconditions, you probably need to switch to a
different way of doing what you want to achieve.

This lint can automatically wrap the calls in `unsafe` blocks, but this
obviously cannot verify that the preconditions of the `unsafe`
functions are fulfilled, so that is still up to the user.

The lint is currently "allow" by default, but that might change in the
future.

Source: [`allowed-by-default`](https://doc.rust-lang.org/1.100.1/rustc/lints/listing/allowed-by-default.html#deprecated-safe-2024).
