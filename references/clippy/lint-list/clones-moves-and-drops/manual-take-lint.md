# `clippy::manual_take` (complexity)

Group: `clippy::complexity`. Default level: warn. Added in: 1.95.0.

Message: manual `mem::take` implementation

## What it does

Detects manual re-implementations of `std::mem::take`.

## Why is this bad?

Because the function call is shorter and easier to read.

## Known issues

Currently the lint only detects cases involving `bool`s.

## Example

```rust,no_run
let mut x = true;
let _ = if x {
    x = false;
    true
} else {
    false
};
```

Use instead:

```rust,no_run
let mut x = true;
let _ = std::mem::take(&mut x);
```

## Configuration

- [`msrv`](../../configuration/lint-configuration/msrv.md) (default: `current version`)

Source: [`manual_take.rs`](https://github.com/rust-lang/rust/blob/1.100.1/src/tools/clippy/clippy_lints/src/manual_take.rs#L11).
