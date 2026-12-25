# `transmute`: what it does and what it requires

```rust
pub const unsafe fn transmute<Src, Dst>(src: Src) -> Dst
```

`std::intrinsics::transmute`, also `std::mem::transmute`, `core::intrinsics::transmute`, `core::mem::transmute`. Stable since 1.0.0; const since 1.56.0. Deprecated: import this function via the `mem` module instead.

Reinterprets the bits of a value of one type as another type.

Both types must have the same size. Compilation will fail if this is not guaranteed.

`transmute` is semantically equivalent to a bitwise move of one type
into another. It copies the bits from the source value into the
destination value, then forgets the original. Note that source and destination
are passed by-value, which means if `Src` or `Dst` contain padding, that padding
is *not* guaranteed to be preserved by `transmute`.

Both the argument and the result must be [valid](../../../unsafe-rust/meet-safe-and-unsafe/what-unsafe-rust-can-do.md) at
their given type. Violating this condition leads to [undefined behavior](../../../language/unsafety/behavior-considered-undefined.md). The compiler
will generate code *assuming that you, the programmer, ensure that there will never be
undefined behavior*. It is therefore your responsibility to guarantee that every value
passed to `transmute` is valid at both types `Src` and `Dst`. Failing to uphold this condition
may lead to unexpected and unstable compilation results. This makes `transmute` **incredibly
unsafe**. `transmute` should be the absolute last resort.

Because `transmute` is a by-value operation, alignment of the *transmuted values
themselves* is not a concern. As with any other function, the compiler already ensures
both `Src` and `Dst` are properly aligned. However, when transmuting values that *point
elsewhere* (such as pointers, references, boxes…), the caller has to ensure proper
alignment of the pointed-to values.

The [nomicon](../../../unsafe-rust/type-conversions/transmutes.md) has additional documentation.

Source: [`intrinsics`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/intrinsics/mod.rs#L922).
