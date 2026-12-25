# `clippy::extend_with_drain` (perf)

Group: `clippy::perf`. Default level: warn. Added in: 1.55.0.

Message: using vec.append(&mut vec) to move the full range of a vector to another

## What it does

Checks for occurrences where one vector gets extended instead of append

## Why is this bad?

Using `append` instead of `extend` is more concise and faster

## Example

```rust,no_run
let mut a = vec![1, 2, 3];
let mut b = vec![4, 5, 6];

a.extend(b.drain(..));
```

Use instead:

```rust,no_run
let mut a = vec![1, 2, 3];
let mut b = vec![4, 5, 6];

a.append(&mut b);
```

Source: [`methods/mod.rs`](https://github.com/rust-lang/rust/blob/1.100.1/src/tools/clippy/clippy_lints/src/methods/mod.rs#L706).
