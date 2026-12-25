# `internal_features` lint (warn by default)

The `internal_features` lint detects unstable features enabled with
the [`feature` attribute](../../../unstable-features/the-unstable-book.md) that are internal to the compiler or standard
library.

## Example

```rust
#![feature(rustc_attrs)]
```

This will produce:

```text
warning: the feature `rustc_attrs` is internal to the compiler or standard library
 --> lint_example.rs:1:12
  |
1 | #![feature(rustc_attrs)]
  |            ^^^^^^^^^^^
  |
  = note: using it is strongly discouraged
  = note: `#[warn(internal_features)]` on by default
```

## Explanation

These features are an implementation detail of the compiler and standard
library and are not supposed to be used in user code.

Source: [`warn-by-default`](https://doc.rust-lang.org/1.100.1/rustc/lints/listing/warn-by-default.html#internal-features).
