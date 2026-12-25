# `clippy::search_is_some` (nursery)

Group: `clippy::nursery`. Default level: allow. Added in: pre 1.29.0.

Message: using an iterator or string search followed by `is_some()` or `is_none()`, which is more succinctly expressed as a call to `any()` or `contains()` (with negation in case of `is_none()`)

## What it does

Checks for an iterator or string search (such as `find()`,
`position()`, or `rposition()`) followed by a call to `is_some()` or `is_none()`.

## Why is this bad?

Readability, this can be written more concisely as:

* `_.any(_)`, or `_.contains(_)` for `is_some()`,
* `!_.any(_)`, or `!_.contains(_)` for `is_none()`.

## Example

```rust,no_run
let vec = vec![1];
vec.iter().find(|x| **x == 0).is_some();

"hello world".find("world").is_none();
```

Use instead:

```rust,no_run
let vec = vec![1];
vec.iter().any(|x| *x == 0);

!"hello world".contains("world");
```

Source: [`methods/mod.rs`](https://github.com/rust-lang/rust/blob/1.100.1/src/tools/clippy/clippy_lints/src/methods/mod.rs#L3479).
