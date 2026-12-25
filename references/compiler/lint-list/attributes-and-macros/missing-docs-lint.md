# `missing_docs` lint (allowed by default)

The `missing_docs` lint detects missing documentation for public items.

## Example

```rust,compile_fail
#![deny(missing_docs)]
pub fn foo() {}
```

This will produce:

```text
error: missing documentation for the crate
 --> lint_example.rs:1:1
  |
1 | / #![deny(missing_docs)]
2 | | fn main() {
3 | | pub fn foo() {}
4 | | }
  | |_^
  |
note: the lint level is defined here
 --> lint_example.rs:1:9
  |
1 | #![deny(missing_docs)]
  |         ^^^^^^^^^^^^
```

## Explanation

This lint is intended to ensure that a library is well-documented.
Items without documentation can be difficult for users to understand
how to use properly.

This lint is "allow" by default because it can be noisy, and not all
projects may want to enforce everything to be documented.

Source: [`allowed-by-default`](https://doc.rust-lang.org/1.100.1/rustc/lints/listing/allowed-by-default.html#missing-docs).
