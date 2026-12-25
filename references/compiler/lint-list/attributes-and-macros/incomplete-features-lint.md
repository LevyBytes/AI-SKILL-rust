# `incomplete_features` lint (warn by default)

The `incomplete_features` lint detects unstable features enabled with
the [`feature` attribute](../../../unstable-features/the-unstable-book.md) that may function improperly in some or all
cases.

## Example

```rust
#![feature(generic_const_exprs)]
```

This will produce:

```text
warning: the feature `generic_const_exprs` is incomplete and may not be safe to use and/or cause compiler crashes
 --> lint_example.rs:1:12
  |
1 | #![feature(generic_const_exprs)]
  |            ^^^^^^^^^^^^^^^^^^^
  |
  = note: see issue #76560 <https://github.com/rust-lang/rust/issues/76560> for more information
  = note: `#[warn(incomplete_features)]` on by default
```

## Explanation

Although it is encouraged for people to experiment with unstable
features, some of them are known to be incomplete or faulty. This lint
is a signal that the feature has not yet been finished, and you may
experience problems with it.

Source: [`warn-by-default`](https://doc.rust-lang.org/1.100.1/rustc/lints/listing/warn-by-default.html#incomplete-features).
