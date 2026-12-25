# `clippy::iter_out_of_bounds` (suspicious)

Group: `clippy::suspicious`. Default level: warn. Added in: 1.74.0.

Message: calls to `.take()` or `.skip()` that are out of bounds

## What it does

Looks for iterator combinator calls such as `.take(x)` or `.skip(x)`
where `x` is greater than the amount of items that an iterator will produce.

## Why is this bad?

Taking or skipping more items than there are in an iterator either creates an iterator
with all items from the original iterator or an iterator with no items at all.
This is most likely not what the user intended to do.

## Example

```rust,no_run
for _ in [1, 2, 3].iter().take(4) {}
```

Use instead:

```rust,no_run
for _ in [1, 2, 3].iter() {}
```

Source: [`methods/mod.rs`](https://github.com/rust-lang/rust/blob/1.100.1/src/tools/clippy/clippy_lints/src/methods/mod.rs#L1533).
