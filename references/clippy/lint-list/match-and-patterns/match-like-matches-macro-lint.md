# `clippy::match_like_matches_macro` (style)

Group: `clippy::style`. Default level: warn. Added in: 1.47.0.

Message: a match that could be written with the matches! macro

## What it does

Checks for `match`  or `if let` expressions producing a
`bool` that could be written using `matches!`

## Why is this bad?

Readability and needless complexity.

## Known problems

This lint falsely triggers, if there are arms with
`cfg` attributes that remove an arm evaluating to `false`.

## Example

```rust,no_run
let x = Some(5);

let a = match x {
    Some(0) => true,
    _ => false,
};

let a = if let Some(0) = x {
    true
} else {
    false
};
```

Use instead:

```rust,no_run
let x = Some(5);
let a = matches!(x, Some(0));
```

## Configuration

- [`msrv`](../../configuration/lint-configuration/msrv.md) (default: `current version`)

Source: [`matches/mod.rs`](https://github.com/rust-lang/rust/blob/1.100.1/src/tools/clippy/clippy_lints/src/matches/mod.rs#L327).
