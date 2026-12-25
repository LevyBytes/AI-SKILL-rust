# `clippy::manual_unwrap_or_default` (suspicious)

Group: `clippy::suspicious`. Default level: warn. Added in: 1.79.0.

Message: check if a `match` or `if let` can be simplified with `unwrap_or_default`

## What it does

Checks if a `match` or `if let` expression can be simplified using
`.unwrap_or_default()`.

## Why is this bad?

It can be done in one call with `.unwrap_or_default()`.

## Example

```rust,no_run
let x: Option<String> = Some(String::new());
let y: String = match x {
    Some(v) => v,
    None => String::new(),
};

let x: Option<Vec<String>> = Some(Vec::new());
let y: Vec<String> = if let Some(v) = x {
    v
} else {
    Vec::new()
};
```

Use instead:

```rust,no_run
let x: Option<String> = Some(String::new());
let y: String = x.unwrap_or_default();

let x: Option<Vec<String>> = Some(Vec::new());
let y: Vec<String> = x.unwrap_or_default();
```

Source: [`matches/mod.rs`](https://github.com/rust-lang/rust/blob/1.100.1/src/tools/clippy/clippy_lints/src/matches/mod.rs#L225).
