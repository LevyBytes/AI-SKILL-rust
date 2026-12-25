# `clippy::index_refutable_slice` (pedantic)

Group: `clippy::pedantic`. Default level: allow. Added in: 1.59.0.

Message: avoid indexing on slices which could be destructed

## What it does

The lint checks for slice bindings in patterns that are only used to
access individual slice values.

## Why is this bad?

Accessing slice values using indices can lead to panics. Using refutable
patterns can avoid these. Binding to individual values also improves the
readability as they can be named.

## Limitations

This lint currently only checks for immutable access inside `if let`
patterns.

## Example

```rust,no_run
let slice: Option<&[u32]> = Some(&[1, 2, 3]);

if let Some(slice) = slice {
    println!("{}", slice[0]);
}
```

Use instead:

```rust,no_run
let slice: Option<&[u32]> = Some(&[1, 2, 3]);

if let Some(&[first, ..]) = slice {
    println!("{}", first);
}
```

## Configuration

- [`max-suggested-slice-pattern-length`](../../configuration/lint-configuration/code-style/loop-reborrow-and-slice-pattern-options.md#max-suggested-slice-pattern-length): When Clippy suggests using a slice pattern, this is the maximum number of elements allowed in the slice pattern that is suggested. If more elements are necessary, the lint is suppressed. For example, `[_, _, _, e, ..]` is a slice pattern with 4 elements. (default: `3`)
- [`msrv`](../../configuration/lint-configuration/msrv.md) (default: `current version`)

Source: [`index_refutable_slice.rs`](https://github.com/rust-lang/rust/blob/1.100.1/src/tools/clippy/clippy_lints/src/index_refutable_slice.rs#L19).
