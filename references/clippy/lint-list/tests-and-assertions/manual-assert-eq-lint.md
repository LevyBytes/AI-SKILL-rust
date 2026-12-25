# `clippy::manual_assert_eq` (pedantic)

Group: `clippy::pedantic`. Default level: allow. Added in: 1.97.0.

Message: checks for assertions consisting of an (in)equality check

## What it does

Checks for `assert!` and `debug_assert!` that consist of only an (in)equality check

## Why is this bad?

`assert_{eq,ne}!` and `debug_assert_{eq,ne}!` achieves the same goal, and provides some
additional debug information

## Known problems

This lint cannot determine how large the `Debug` output of the compared values will be.
To avoid producing excessively large assertion output, it ignores comparisons involving
byte-slice-like types. These include byte slices and types that dereference to a byte slice
or implement `AsRef<[u8]>` without also implementing `AsRef<str>`.

## Example

```rust,no_run
assert!(2 * 2 == 4);
assert!(2 * 2 != 5);
debug_assert!(2 * 2 == 4);
debug_assert!(2 * 2 != 5);
```

Use instead:

```rust,no_run
assert_eq!(2 * 2, 4);
assert_ne!(2 * 2, 5);
debug_assert_eq!(2 * 2, 4);
debug_assert_ne!(2 * 2, 5);
```

Source: [`manual_assert_eq.rs`](https://github.com/rust-lang/rust/blob/1.100.1/src/tools/clippy/clippy_lints/src/manual_assert_eq.rs#L12).
