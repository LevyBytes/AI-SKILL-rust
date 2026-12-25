# `duplicate_features` lint (deny by default)

The `duplicate_features` lint detects duplicate features found in
crate-level [`feature` attributes](../../../unstable-features/the-unstable-book.md).

Note: This lint used to be a hard error (E0636).

## Example

```rust,compile_fail
# #![allow(internal_features)]
#![feature(rustc_attrs)]
#![feature(rustc_attrs)]
```

This will produce:

```text
error: the feature `rustc_attrs` has already been enabled
 --> lint_example.rs:3:12
  |
3 | #![feature(rustc_attrs)]
  |            ^^^^^^^^^^^
  |
  = note: `#[deny(duplicate_features)]` on by default
```

## Explanation

Enabling a feature more than once is a no-op.
To avoid this warning, remove the second `feature()` attribute.

Source: [`deny-by-default`](https://doc.rust-lang.org/1.100.1/rustc/lints/listing/deny-by-default.html#duplicate-features).
