# `clippy::iter_nth_zero` (style)

Group: `clippy::style`. Default level: warn. Added in: 1.42.0.

Message: replace `iter.nth(0)` with `iter.next()`

## What it does

Checks for the use of `iter.nth(0)`.

## Why is this bad?

`iter.next()` is equivalent to
`iter.nth(0)`, as they both consume the next element,
 but is more readable.

## Example

```rust,no_run
# use std::collections::HashSet;
# let mut s = HashSet::new();
# s.insert(1);
let x = s.iter().nth(0);
```

Use instead:

```rust,no_run
# use std::collections::HashSet;
# let mut s = HashSet::new();
# s.insert(1);
let x = s.iter().next();
```

Source: [`methods/mod.rs`](https://github.com/rust-lang/rust/blob/1.100.1/src/tools/clippy/clippy_lints/src/methods/mod.rs#L1440).
