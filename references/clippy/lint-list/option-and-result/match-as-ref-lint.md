# `clippy::match_as_ref` (complexity)

Group: `clippy::complexity`. Default level: warn. Added in: pre 1.29.0.

Message: a `match` on an Option value instead of using `as_ref()` or `as_mut`

## What it does

Checks for match which is used to add a reference to an
`Option` value.

## Why is this bad?

Using `as_ref()` or `as_mut()` instead is shorter.

## Example

```rust,no_run
let x: Option<()> = None;

let r: Option<&()> = match x {
    None => None,
    Some(ref v) => Some(v),
};
```

Use instead:

```rust,no_run
let x: Option<()> = None;

let r: Option<&()> = x.as_ref();
```

Source: [`matches/mod.rs`](https://github.com/rust-lang/rust/blob/1.100.1/src/tools/clippy/clippy_lints/src/matches/mod.rs#L262).
