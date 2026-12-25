# `clippy::filter_next` (complexity)

Group: `clippy::complexity`. Default level: warn. Added in: pre 1.29.0.

Message: using `filter(p).next()`, which is more succinctly expressed as `.find(p)`

## What it does

Checks for usage of `_.filter(_).next()`.

## Why is this bad?

Readability, this can be written more concisely as
`_.find(_)`.

## Example

```rust,no_run
# let vec = vec![1];
vec.iter().filter(|x| **x == 0).next();
```

Use instead:

```rust,no_run
# let vec = vec![1];
vec.iter().find(|x| **x == 0);
```

Source: [`methods/mod.rs`](https://github.com/rust-lang/rust/blob/1.100.1/src/tools/clippy/clippy_lints/src/methods/mod.rs#L853).
