# `clippy::unnecessary_map_on_constructor` (complexity)

Group: `clippy::complexity`. Default level: warn. Added in: 1.74.0.

Message: using `map`/`map_err` on `Option` or `Result` constructors

## What it does

Suggests removing the use of a `map()` (or `map_err()`) method when an `Option` or `Result`
is being constructed.

## Why is this bad?

It introduces unnecessary complexity. Instead, the function can be called before
constructing the `Option` or `Result` from its return value.

## Example

```rust,no_run
Some(4).map(i32::swap_bytes)
# ;
```

Use instead:

```rust,no_run
Some(i32::swap_bytes(4))
# ;
```

Source: [`unnecessary_map_on_constructor.rs`](https://github.com/rust-lang/rust/blob/1.100.1/src/tools/clippy/clippy_lints/src/unnecessary_map_on_constructor.rs#L9).
