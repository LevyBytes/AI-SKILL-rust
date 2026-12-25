# `test_unstable_lint` lint (deny by default)

The `test_unstable_lint` lint tests unstable lints and is perma-unstable.

## Example

```rust
// This lint is intentionally used to test the compiler's behavior
// when an unstable lint is enabled without the corresponding feature gate.
#![allow(test_unstable_lint)]
```

This will produce:

```text
warning: unknown lint: `test_unstable_lint`
 --> lint_example.rs:4:10
  |
4 | #![allow(test_unstable_lint)]
  |          ^^^^^^^^^^^^^^^^^^
  |
  = note: the `test_unstable_lint` lint is unstable
  = help: add `#![feature(test_unstable_lint)]` to the crate attributes to enable
  = note: this compiler was built on 2026-11-25; consider upgrading it if it is out of date
  = note: `#[warn(unknown_lints)]` on by default
```

## Explanation

In order to test the behavior of unstable lints, a permanently-unstable
lint is required. This lint can be used to trigger warnings and errors
from the compiler related to unstable lints.

Source: [`deny-by-default`](https://doc.rust-lang.org/1.100.1/rustc/lints/listing/deny-by-default.html#test-unstable-lint).
