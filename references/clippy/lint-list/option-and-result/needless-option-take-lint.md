# `clippy::needless_option_take` (complexity)

Group: `clippy::complexity`. Default level: warn. Added in: 1.62.0.

Message: using `.as_ref().take()` on a temporary value

## What it does

Checks for calling `take` function after `as_ref`.

## Why is this bad?

Redundant code. `take` writes `None` to its argument.
In this case the modification is useless as it's a temporary that cannot be read from afterwards.

## Example

```rust,no_run
let x = Some(3);
x.as_ref().take();
```

Use instead:

```rust,no_run
let x = Some(3);
x.as_ref();
```

Source: [`methods/mod.rs`](https://github.com/rust-lang/rust/blob/1.100.1/src/tools/clippy/clippy_lints/src/methods/mod.rs#L2680).
