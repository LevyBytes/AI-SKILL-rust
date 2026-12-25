# `clippy::elidable_lifetime_names` (pedantic)

Group: `clippy::pedantic`. Default level: allow. Added in: 1.87.0.

Message: lifetime name that can be replaced with the anonymous lifetime

## What it does

Checks for lifetime annotations which can be replaced with anonymous lifetimes (`'_`).

## Why is this bad?

The additional lifetimes can make the code look more complicated.

## Known problems

This lint ignores functions with `where` clauses that reference
lifetimes to prevent false positives.

## Example

```rust,no_run
# use std::str::Chars;
fn f<'a>(x: &'a str) -> Chars<'a> {
    x.chars()
}
```

Use instead:

```rust,no_run
# use std::str::Chars;
fn f(x: &str) -> Chars<'_> {
    x.chars()
}
```

Source: [`lifetimes.rs`](https://github.com/rust-lang/rust/blob/1.100.1/src/tools/clippy/clippy_lints/src/lifetimes.rs#L30).
