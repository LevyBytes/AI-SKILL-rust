# `clippy::box_default` (style)

Group: `clippy::style`. Default level: warn. Added in: 1.66.0.

Message: Using Box::new(T::default()) instead of Box::default()

## What it does

checks for `Box::new(Default::default())`, which can be written as
`Box::default()`.

## Why is this bad?

`Box::default()` is equivalent and more concise.

## Example

```rust,no_run
let x: Box<String> = Box::new(Default::default());
```

Use instead:

```rust,no_run
let x: Box<String> = Box::default();
```

Source: [`box_default.rs`](https://github.com/rust-lang/rust/blob/1.100.1/src/tools/clippy/clippy_lints/src/box_default.rs#L14).
