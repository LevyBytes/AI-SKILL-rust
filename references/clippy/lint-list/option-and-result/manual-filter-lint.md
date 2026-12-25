# `clippy::manual_filter` (complexity)

Group: `clippy::complexity`. Default level: warn. Added in: 1.66.0.

Message: reimplementation of `filter`

## What it does

Checks for usage of `match` which could be implemented using `filter`

## Why is this bad?

Using the `filter` method is clearer and more concise.

## Example

```rust,no_run
match Some(0) {
    Some(x) => if x % 2 == 0 {
                    Some(x)
               } else {
                    None
                },
    None => None,
};
```

Use instead:

```rust,no_run
Some(0).filter(|&x| x % 2 == 0);
```

Source: [`matches/mod.rs`](https://github.com/rust-lang/rust/blob/1.100.1/src/tools/clippy/clippy_lints/src/matches/mod.rs#L112).
