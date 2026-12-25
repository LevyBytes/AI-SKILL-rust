# `clippy::while_float` (nursery)

Group: `clippy::nursery`. Default level: allow. Added in: 1.80.0.

Message: while loops comparing floating point values

## What it does

Checks for while loops comparing floating point values.

## Why is this bad?

If you increment floating point values, errors can compound,
so, use integers instead if possible.

## Known problems

The lint will catch all while loops comparing floating point
values without regarding the increment.

## Example

```rust,no_run
let mut x = 0.0;
while x < 42.0 {
    x += 1.0;
}
```

Use instead:

```rust,no_run
let mut x = 0;
while x < 42 {
    x += 1;
}
```

Source: [`loops/mod.rs`](https://github.com/rust-lang/rust/blob/1.100.1/src/tools/clippy/clippy_lints/src/loops/mod.rs#L697).
