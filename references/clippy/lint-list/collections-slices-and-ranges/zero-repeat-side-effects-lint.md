# `clippy::zero_repeat_side_effects` (suspicious)

Group: `clippy::suspicious`. Default level: warn. Added in: 1.79.0.

Message: usage of zero-sized initializations of arrays or vecs causing side effects

## What it does

Checks for array or vec initializations which contain an expression with side effects,
but which have a repeat count of zero.

## Why is this bad?

Such an initialization, despite having a repeat length of 0, will still call the inner function.
This may not be obvious and as such there may be unintended side effects in code.

## Example

```rust,no_run
fn side_effect() -> i32 {
    println!("side effect");
    10
}
let a = [side_effect(); 0];
```

Use instead:

```rust,no_run
fn side_effect() -> i32 {
    println!("side effect");
    10
}
side_effect();
let a: [i32; 0] = [];
```

Source: [`zero_repeat_side_effects.rs`](https://github.com/rust-lang/rust/blob/1.100.1/src/tools/clippy/clippy_lints/src/zero_repeat_side_effects.rs#L12).
