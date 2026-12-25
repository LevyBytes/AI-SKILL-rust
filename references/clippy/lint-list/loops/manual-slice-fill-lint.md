# `clippy::manual_slice_fill` (style)

Group: `clippy::style`. Default level: warn. Added in: 1.86.0.

Message: manually filling a slice with a value

## What it does

Checks for manually filling a slice with a value.

## Why is this bad?

Using the `fill` method is more idiomatic and concise.

## Example

```rust,no_run
let mut some_slice = [1, 2, 3, 4, 5];
for i in 0..some_slice.len() {
    some_slice[i] = 0;
}
```

Use instead:

```rust,no_run
let mut some_slice = [1, 2, 3, 4, 5];
some_slice.fill(0);
```

## Configuration

- [`msrv`](../../configuration/lint-configuration/msrv.md) (default: `current version`)

Source: [`loops/mod.rs`](https://github.com/rust-lang/rust/blob/1.100.1/src/tools/clippy/clippy_lints/src/loops/mod.rs#L426).
