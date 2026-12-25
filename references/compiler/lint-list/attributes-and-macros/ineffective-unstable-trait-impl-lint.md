# `ineffective_unstable_trait_impl` lint (deny by default)

The `ineffective_unstable_trait_impl` lint detects `#[unstable]` attributes which are not used.

## Example

```rust,compile_fail
#![feature(staged_api)]

#[derive(Clone)]
#[stable(feature = "x", since = "1")]
struct S {}

#[unstable(feature = "y", issue = "none")]
impl Copy for S {}
```

This will produce:

```text
error: an `#[unstable]` annotation here has no effect
 --> lint_example.rs:8:1
  |
8 | #[unstable(feature = "y", issue = "none")]
  | ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  |
  = note: see issue #55436 <https://github.com/rust-lang/rust/issues/55436> for more information
  = note: `#[deny(ineffective_unstable_trait_impl)]` on by default
```

## Explanation

`staged_api` does not currently support using a stability attribute on `impl` blocks.
`impl`s are always stable if both the type and trait are stable, and always unstable otherwise.

Source: [`deny-by-default`](https://doc.rust-lang.org/1.100.1/rustc/lints/listing/deny-by-default.html#ineffective-unstable-trait-impl).
