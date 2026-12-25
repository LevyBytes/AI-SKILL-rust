# `clippy::iter_count` (complexity)

Group: `clippy::complexity`. Default level: warn. Added in: 1.52.0.

Message: replace `.iter().count()` with `.len()`

## What it does

Checks for the use of `.iter().count()`.

## Why is this bad?

`.len()` is more efficient and more
readable.

## Example

```rust,no_run
let some_vec = vec![0, 1, 2, 3];

some_vec.iter().count();
&some_vec[..].iter().count();
```

Use instead:

```rust,no_run
let some_vec = vec![0, 1, 2, 3];

some_vec.len();
&some_vec[..].len();
```

Source: [`methods/mod.rs`](https://github.com/rust-lang/rust/blob/1.100.1/src/tools/clippy/clippy_lints/src/methods/mod.rs#L1275).
