# `clippy::skip_while_next` (complexity)

Group: `clippy::complexity`. Default level: warn. Added in: 1.42.0.

Message: using `skip_while(p).next()`, which is more succinctly expressed as `.find(!p)`

## What it does

Checks for usage of `_.skip_while(condition).next()`.

## Why is this bad?

Readability, this can be written more concisely as
`_.find(!condition)`.

## Example

```rust,no_run
# let vec = vec![1];
vec.iter().skip_while(|x| **x == 0).next();
```

Use instead:

```rust,no_run
# let vec = vec![1];
vec.iter().find(|x| **x != 0);
```

Source: [`methods/mod.rs`](https://github.com/rust-lang/rust/blob/1.100.1/src/tools/clippy/clippy_lints/src/methods/mod.rs#L3641).
