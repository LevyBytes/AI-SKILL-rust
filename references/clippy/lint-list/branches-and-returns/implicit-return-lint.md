# `clippy::implicit_return` (restriction)

Group: `clippy::restriction`. Default level: allow. Added in: 1.33.0.

Message: use a return statement like `return expr` instead of an expression

## What it does

Checks for missing return statements at the end of a block.

## Why restrict this?

Omitting the return keyword whenever possible is idiomatic Rust code, but:

* Programmers coming from other languages might prefer the expressiveness of `return`.
* It's possible to miss the last returning statement because the only difference is a missing `;`.
* Especially in bigger code with multiple return paths, having a `return` keyword makes it easier to find the
  corresponding statements.

## Example

```rust,no_run
fn foo(x: usize) -> usize {
    x
}
```

add return

```rust,no_run
fn foo(x: usize) -> usize {
    return x;
}
```

Source: [`implicit_return.rs`](https://github.com/rust-lang/rust/blob/1.100.1/src/tools/clippy/clippy_lints/src/implicit_return.rs#L13).
