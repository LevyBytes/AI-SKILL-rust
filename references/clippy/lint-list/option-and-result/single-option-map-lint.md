# `clippy::single_option_map` (nursery)

Group: `clippy::nursery`. Default level: allow. Added in: 1.87.0.

Message: Checks for functions with method calls to `.map(_)` on an arg of type `Option` as the outermost expression.

## What it does

Checks for functions with method calls to `.map(_)` on an arg
of type `Option` as the outermost expression.

## Why is this bad?

Taking and returning an `Option<T>` may require additional
`Some(_)` and `unwrap` if all you have is a `T`.

## Example

```rust,no_run
fn double(param: Option<u32>) -> Option<u32> {
    param.map(|x| x * 2)
}
```

Use instead:

```rust,no_run
fn double(param: u32) -> u32 {
    param * 2
}
```

Source: [`single_option_map.rs`](https://github.com/rust-lang/rust/blob/1.100.1/src/tools/clippy/clippy_lints/src/single_option_map.rs#L11).
