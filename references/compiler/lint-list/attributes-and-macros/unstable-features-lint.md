# `unstable_features` lint (allowed by default)

The `unstable_features` lint detects uses of `#![feature]`.

## Example

```rust,compile_fail
#![deny(unstable_features)]
#![feature(test)]
```

This will produce:

```text
error: use of an unstable feature
 --> lint_example.rs:2:12
  |
2 | #![feature(test)]
  |            ^^^^
  |
note: the lint level is defined here
 --> lint_example.rs:1:9
  |
1 | #![deny(unstable_features)]
  |         ^^^^^^^^^^^^^^^^^
```

## Explanation

In larger nightly-based projects which

* consist of a multitude of crates where a subset of crates has to compile on
  stable either unconditionally or depending on a `cfg` flag to for example
  allow stable users to depend on them,
* don't use nightly for experimental features but for, e.g., unstable options only,

this lint may come in handy to enforce policies of these kinds.

Source: [`allowed-by-default`](https://doc.rust-lang.org/1.100.1/rustc/lints/listing/allowed-by-default.html#unstable-features).
