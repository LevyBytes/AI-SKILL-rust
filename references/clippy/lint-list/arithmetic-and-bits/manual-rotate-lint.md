# `clippy::manual_rotate` (style)

Group: `clippy::style`. Default level: warn. Added in: 1.81.0.

Message: using bit shifts to rotate integers

## What it does

It detects manual bit rotations that could be rewritten using standard
functions `rotate_left` or `rotate_right`.

## Why is this bad?

Calling the function better conveys the intent.

## Known issues

Currently, the lint only catches shifts by constant amount.

## Example

```rust,no_run
let x = 12345678_u32;
let _ = (x >> 8) | (x << 24);
```

Use instead:

```rust,no_run
let x = 12345678_u32;
let _ = x.rotate_right(8);
```

Source: [`manual_rotate.rs`](https://github.com/rust-lang/rust/blob/1.100.1/src/tools/clippy/clippy_lints/src/manual_rotate.rs#L11).
