# `clippy::manual_inspect` (complexity)

Group: `clippy::complexity`. Default level: warn. Added in: 1.81.0.

Message: use of `map` returning the original item

## What it does

Checks for uses of `map` which return the original item.

## Why is this bad?

`inspect` is both clearer in intent and shorter.

## Example

```rust,no_run
let x = Some(0).map(|x| { println!("{x}"); x });
```

Use instead:

```rust,no_run
let x = Some(0).inspect(|x| println!("{x}"));
```

Source: [`methods/mod.rs`](https://github.com/rust-lang/rust/blob/1.100.1/src/tools/clippy/clippy_lints/src/methods/mod.rs#L1904).
