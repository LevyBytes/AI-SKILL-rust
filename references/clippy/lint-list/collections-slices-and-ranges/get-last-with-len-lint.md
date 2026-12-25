# `clippy::get_last_with_len` (complexity)

Group: `clippy::complexity`. Default level: warn. Added in: 1.37.0.

Message: Using `x.get(x.len() - 1)` when `x.last()` is correct and simpler

## What it does

Checks for usage of `x.get(x.len() - 1)` instead of
`x.last()`.

## Why is this bad?

Using `x.last()` is easier to read and has the same
result.

Note that using `x[x.len() - 1]` is semantically different from
`x.last()`.  Indexing into the array will panic on out-of-bounds
accesses, while `x.get()` and `x.last()` will return `None`.

There is another lint (get_unwrap) that covers the case of using
`x.get(index).unwrap()` instead of `x[index]`.

## Example

```rust,no_run
let x = vec![2, 3, 5];
let last_element = x.get(x.len() - 1);
```

Use instead:

```rust,no_run
let x = vec![2, 3, 5];
let last_element = x.last();
```

Source: [`methods/mod.rs`](https://github.com/rust-lang/rust/blob/1.100.1/src/tools/clippy/clippy_lints/src/methods/mod.rs#L989).
