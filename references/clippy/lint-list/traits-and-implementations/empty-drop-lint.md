# `clippy::empty_drop` (restriction)

Group: `clippy::restriction`. Default level: allow. Added in: 1.62.0.

Message: empty `Drop` implementations

## What it does

Checks for empty `Drop` implementations.

## Why restrict this?

Empty `Drop` implementations have no effect when dropping an instance of the type. They are
most likely useless. However, an empty `Drop` implementation prevents a type from being
destructured, which might be the intention behind adding the implementation as a marker.

## Example

```rust,no_run
struct S;

impl Drop for S {
    fn drop(&mut self) {}
}
```

Use instead:

```rust,no_run
struct S;
```

Source: [`empty_drop.rs`](https://github.com/rust-lang/rust/blob/1.100.1/src/tools/clippy/clippy_lints/src/empty_drop.rs#L7).
