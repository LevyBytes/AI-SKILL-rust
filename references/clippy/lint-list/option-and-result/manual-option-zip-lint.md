# `clippy::manual_option_zip` (complexity)

Group: `clippy::complexity`. Default level: warn. Added in: 1.96.0.

Message: manual reimplementation of `Option::zip`

## What it does

Checks for usage of `a.and_then(|a| b.map(|b| (a, b)))` which can be
more concisely expressed as `a.zip(b)`.

## Why is this bad?

`Option::zip` is more concise and directly expresses the intent of
combining two `Option` values into a tuple.

## Example

```rust,no_run
let a: Option<i32> = Some(1);
let b: Option<i32> = Some(2);
let _ = a.and_then(|x| b.map(|y| (x, y)));
```

Use instead:

```rust,no_run
let a: Option<i32> = Some(1);
let b: Option<i32> = Some(2);
let _ = a.zip(b);
```

Source: [`methods/mod.rs`](https://github.com/rust-lang/rust/blob/1.100.1/src/tools/clippy/clippy_lints/src/methods/mod.rs#L2018).
