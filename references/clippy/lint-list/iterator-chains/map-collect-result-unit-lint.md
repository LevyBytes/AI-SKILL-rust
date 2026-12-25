# `clippy::map_collect_result_unit` (style)

Group: `clippy::style`. Default level: warn. Added in: 1.49.0.

Message: using `.map(_).collect::<Result<(),_>()`, which can be replaced with `try_for_each`

## What it does

Checks for usage of `_.map(_).collect::<Result<(), _>()`.

## Why is this bad?

Using `try_for_each` instead is more readable and idiomatic.

## Example

```rust,no_run
(0..3).map(|t| Err(t)).collect::<Result<(), _>>();
```

Use instead:

```rust,no_run
(0..3).try_for_each(|t| Err(t));
```

Source: [`methods/mod.rs`](https://github.com/rust-lang/rust/blob/1.100.1/src/tools/clippy/clippy_lints/src/methods/mod.rs#L2239).
