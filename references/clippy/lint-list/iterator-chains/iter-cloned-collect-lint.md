# `clippy::iter_cloned_collect` (style)

Group: `clippy::style`. Default level: warn. Added in: pre 1.29.0.

Message: using `.cloned().collect()` on slice to create a `Vec`

## What it does

Checks for the use of `.cloned().collect()` on slice to
create a `Vec`.

## Why is this bad?

`.to_vec()` is clearer

## Example

```rust,no_run
let s = [1, 2, 3, 4, 5];
let s2: Vec<isize> = s[..].iter().cloned().collect();
```

The better use would be:

```rust,no_run
let s = [1, 2, 3, 4, 5];
let s2: Vec<isize> = s.to_vec();
```

Source: [`methods/mod.rs`](https://github.com/rust-lang/rust/blob/1.100.1/src/tools/clippy/clippy_lints/src/methods/mod.rs#L1251).
