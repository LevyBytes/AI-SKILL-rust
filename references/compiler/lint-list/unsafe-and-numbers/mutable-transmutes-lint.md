# `mutable_transmutes` lint (deny by default)

The `mutable_transmutes` lint catches transmuting from `&T` to `&mut T` because it is [undefined behavior](../../../language/unsafety/behavior-considered-undefined.md).

## Example

```rust,compile_fail
unsafe {
    let y = std::mem::transmute::<&i32, &mut i32>(&5);
}
```

This will produce:

```text
error: transmuting &T to &mut T is undefined behavior, even if the reference is unused, consider instead using an UnsafeCell
 --> lint_example.rs:3:13
  |
3 |     let y = std::mem::transmute::<&i32, &mut i32>(&5);
  |             ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  |
  = note: `#[deny(mutable_transmutes)]` on by default
```

## Explanation

Certain assumptions are made about aliasing of data, and this transmute
violates those assumptions. Consider using [`UnsafeCell`](../../../core/cell/unsafe-cell-struct/unsafe-cell-struct.md) instead.

Source: [`deny-by-default`](https://doc.rust-lang.org/1.100.1/rustc/lints/listing/deny-by-default.html#mutable-transmutes).
