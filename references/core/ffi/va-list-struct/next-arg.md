# `VaList`: `next_arg`

```rust
pub unsafe fn next_arg<T: VaArgSafe>(&mut self) -> T
```

`impl<'f> VaList<'f>`. Stable since 1.99.0; const is nightly-only: `const_c_variadic`.

Read the next argument from the variable argument list.

Only types that implement [`VaArgSafe`](../va-arg-safe-trait.md) can be read from a variable argument list.

## Safety

This function is safe to call only if all of the following conditions are satisfied:

- There is another c-variadic argument to read.
- The actual type of the argument `U` is compatible with `T` (as defined below).
- If `U` and `T` are both integer types, then the value passed by the caller must be
representable in both types.
- If `T` is not [`Copy`](../../marker/copy-trait/copy-trait.md), then it must not have already been read using `next_arg`
on a [`clone`](clone-and-drop.md)d copy of this `VaList`.
(Currently, all types implementing [`VaArgSafe`](../va-arg-safe-trait.md) also implement [`Copy`](../../marker/copy-trait/copy-trait.md),
but this may change in the future.)

Types `T` and `U` are compatible when:

- `T` and `U` are the same type.
- `T` and `U` are integer types of the same size.
- `T` and `U` are both pointers, and their target types are compatible.
- `T` is a pointer to [`c_void`](../c-void-enum.md) and `U` is a pointer to [`i8`](../../primitive-types/integer-types/signed-types.md) or [`u8`](../../primitive-types/integer-types/unsigned-types.md), or vice versa.

Source: [`va_list.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/ffi/va_list.rs#L524).
