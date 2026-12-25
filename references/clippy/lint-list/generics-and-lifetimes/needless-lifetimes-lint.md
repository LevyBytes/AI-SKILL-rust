# `clippy::needless_lifetimes` (complexity)

Group: `clippy::complexity`. Default level: warn. Added in: pre 1.29.0.

Message: using explicit lifetimes for references in function arguments when elision rules would allow omitting them

## What it does

Checks for lifetime annotations which can be removed by
relying on lifetime elision.

## Why is this bad?

The additional lifetimes make the code look more
complicated, while there is nothing out of the ordinary going on. Removing
them leads to more readable code.

## Known problems

This lint ignores functions with `where` clauses that reference
lifetimes to prevent false positives.

## Example

```rust,no_run
// Unnecessary lifetime annotations
fn in_and_out<'a>(x: &'a u8, y: u8) -> &'a u8 {
    x
}
```

Use instead:

```rust,no_run
fn elided(x: &u8, y: u8) -> &u8 {
    x
}
```

Source: [`lifetimes.rs`](https://github.com/rust-lang/rust/blob/1.100.1/src/tools/clippy/clippy_lints/src/lifetimes.rs#L92).
