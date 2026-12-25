# `invalid_value` lint (warn by default)

The `invalid_value` lint detects creating a value that is not valid,
such as a null reference.

## Example

```rust,no_run
# #![allow(unused)]
unsafe {
    let x: &'static i32 = std::mem::zeroed();
}
```

This will produce:

```text
warning: the type `&i32` does not permit zero-initialization
 --> lint_example.rs:4:27
  |
4 |     let x: &'static i32 = std::mem::zeroed();
  |                           ^^^^^^^^^^^^^^^^^^
  |                           |
  |                           this code causes undefined behavior when executed
  |                           help: use `MaybeUninit<T>` instead, and only call `assume_init` after initialization is done
  |
  = note: references must be non-null
  = note: `#[warn(invalid_value)]` on by default
```

## Explanation

In some situations the compiler can detect that the code is creating
an invalid value, which should be avoided.

In particular, this lint will check for improper use of
[`mem::zeroed`](../../../core/mem/zeroed-function.md), [`mem::uninitialized`](../../../core/mem/uninitialized-function.md), [`mem::transmute`](../../../core/intrinsics/transmute/transmute-function.md), and
[`MaybeUninit::assume_init`](../../../core/mem/maybe-uninit-union/assume-init.md) that can cause [undefined behavior](../../../language/unsafety/behavior-considered-undefined.md). The
lint should provide extra information to indicate what the problem is
and a possible solution.

Source: [`warn-by-default`](https://doc.rust-lang.org/1.100.1/rustc/lints/listing/warn-by-default.html#invalid-value).
