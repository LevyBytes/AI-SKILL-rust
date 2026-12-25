# `clippy::explicit_iter_loop` (pedantic)

Group: `clippy::pedantic`. Default level: allow. Added in: pre 1.29.0.

Message: for-looping over `_.iter()` or `_.iter_mut()` when `&_` or `&mut _` would do

## What it does

Checks for loops on `x.iter()` where `&x` will do, and
suggests the latter.

## Why is this bad?

Readability.

## Known problems

False negatives. We currently only warn on some known
types.

## Example

```rust,no_run
// with `y` a `Vec` or slice:
# let y = vec![1];
for x in y.iter() {
    // ..
}
```

Use instead:

```rust,no_run
# let y = vec![1];
for x in &y {
    // ..
}
```

## Configuration

- [`enforce-iter-loop-reborrow`](../../configuration/lint-configuration/code-style/loop-reborrow-and-slice-pattern-options.md#enforce-iter-loop-reborrow): Whether to recommend using implicit into iter for reborrowed values. (default: `false`)

Source: [`loops/mod.rs`](https://github.com/rust-lang/rust/blob/1.100.1/src/tools/clippy/clippy_lints/src/loops/mod.rs#L176).
