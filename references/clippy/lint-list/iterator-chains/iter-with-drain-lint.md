# `clippy::iter_with_drain` (nursery)

Group: `clippy::nursery`. Default level: allow. Added in: 1.61.0.

Message: replace `.drain(..)` with `.into_iter()`

## What it does

Checks for usage of `.drain(..)` on `Vec` and `VecDeque` for iteration.

## Why is this bad?

`.into_iter()` is simpler with better performance.

## Example

```rust,no_run
# use std::collections::HashSet;
let mut foo = vec![0, 1, 2, 3];
let bar: HashSet<usize> = foo.drain(..).collect();
```

Use instead:

```rust,no_run
# use std::collections::HashSet;
let foo = vec![0, 1, 2, 3];
let bar: HashSet<usize> = foo.into_iter().collect();
```

Source: [`methods/mod.rs`](https://github.com/rust-lang/rust/blob/1.100.1/src/tools/clippy/clippy_lints/src/methods/mod.rs#L1634).
