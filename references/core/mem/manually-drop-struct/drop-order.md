# `ManuallyDrop`: controlling the drop order of fields

## `ManuallyDrop` and drop order

Rust has a well-defined [drop order](../../../language/type-system/destructors/destructors.md) of values. To make sure that fields or
locals are dropped in a specific order, reorder the declarations such that
the implicit drop order is the correct one.

It is possible to use `ManuallyDrop` to control the drop order, but this
requires unsafe code and is hard to do correctly in the presence of
unwinding.

For example, if you want to make sure that a specific field is dropped after
the others, make it the last field of a struct:

```rust
struct Context;

struct Widget {
    children: Vec<Widget>,
    // `context` will be dropped after `children`.
    // Rust guarantees that fields are dropped in the order of declaration.
    context: Context,
}
```

Source: [`manually_drop.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/mem/manually_drop.rs#L156).
