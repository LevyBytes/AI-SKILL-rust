# `clippy::manual_map` (style)

Group: `clippy::style`. Default level: warn. Added in: 1.52.0.

Message: reimplementation of `map`

## What it does

Checks for usage of `match` which could be implemented using `map`

## Why is this bad?

Using the `map` method is clearer and more concise.

## Example

```rust,no_run
match Some(0) {
    Some(x) => Some(x + 1),
    None => None,
};
```

Use instead:

```rust,no_run
Some(0).map(|x| x + 1);
```

Source: [`matches/mod.rs`](https://github.com/rust-lang/rust/blob/1.100.1/src/tools/clippy/clippy_lints/src/matches/mod.rs#L140).
