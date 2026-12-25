# `clippy::manual_find` (complexity)

Group: `clippy::complexity`. Default level: warn. Added in: 1.64.0.

Message: manual implementation of `Iterator::find`

## What it does

Checks for manual implementations of Iterator::find

## Why is this bad?

It doesn't affect performance, but using `find` is shorter and easier to read.

## Example

```rust,no_run
fn example(arr: Vec<i32>) -> Option<i32> {
    for el in arr {
        if el == 1 {
            return Some(el);
        }
    }
    None
}
```

Use instead:

```rust,no_run
fn example(arr: Vec<i32>) -> Option<i32> {
    arr.into_iter().find(|&el| el == 1)
}
```

Source: [`loops/mod.rs`](https://github.com/rust-lang/rust/blob/1.100.1/src/tools/clippy/clippy_lints/src/loops/mod.rs#L334).
