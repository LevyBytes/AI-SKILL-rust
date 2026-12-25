# `clippy::redundant_pub_crate` (nursery)

Group: `clippy::nursery`. Default level: allow. Added in: 1.44.0.

Message: Using `pub(crate)` visibility on items that are not crate visible due to the visibility of the module that contains them.

## What it does

Checks for items declared `pub(crate)` that are not crate visible because they
are inside a private module.

## Why is this bad?

Writing `pub(crate)` is misleading when it's redundant due to the parent
module's visibility.

## Example

```rust,no_run
mod internal {
    pub(crate) fn internal_fn() { }
}
```

This function is not visible outside the module and it can be declared with `pub` or
private visibility

```rust,no_run
mod internal {
    pub fn internal_fn() { }
}
```

Source: [`redundant_pub_crate.rs`](https://github.com/rust-lang/rust/blob/1.100.1/src/tools/clippy/clippy_lints/src/redundant_pub_crate.rs#L9).
