# C variadic intrinsics: `va_arg`, `va_copy` and `va_end`

## `va_arg`

```rust
pub const unsafe fn va_arg<T: VaArgSafe>(ap: &mut VaList<'_>) -> T
```

`std::intrinsics::va_arg`, also `core::intrinsics::va_arg`. Nightly-only: `core_intrinsics`.

Loads an argument of type `T` from the `va_list` `ap` and increment the
argument `ap` points to.

### Safety

This function is only sound to call when:

- there is a next variable argument available.
- the next argument's type must be ABI-compatible with the type `T`.
- the next argument must have a properly initialized value of type `T`.

Calling this function with an incompatible type, an invalid value, or when there
are no more variable arguments, is unsound.

## `va_copy`

```rust
pub const fn va_copy<'f>(src: &VaList<'f>) -> VaList<'f>
```

`std::intrinsics::va_copy`, also `core::intrinsics::va_copy`. Nightly-only: `core_intrinsics`.

Duplicates a variable argument list. The returned list is initially at the same position as
the one in `src`, but can be advanced independently.

Codegen backends should not have custom behavior for this intrinsic, they should always use
this fallback implementation. This intrinsic *does not* map to the LLVM `va_copy` intrinsic.

This intrinsic exists only as a hook for Miri and constant evaluation, and is used to detect UB
when a variable argument list is used incorrectly.

## `va_end`

```rust
pub const unsafe fn va_end(ap: &mut VaList<'_>)
```

`std::intrinsics::va_end`, also `core::intrinsics::va_end`. Nightly-only: `core_intrinsics`.

Destroy the variable argument list `ap` after initialization with `va_start` (part of the
desugaring of `...`) or `va_copy`.

Code generation backends should not provide a custom implementation for this intrinsic. This
intrinsic *does not* map to the LLVM `va_end` intrinsic.

This function is a no-op on all current targets, but used as a hook for const evaluation to
detect UB when a variable argument list is used incorrectly.

### Safety

`ap` must not be used to access variable arguments after this call.

Source: [`intrinsics`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/intrinsics/mod.rs#L3869).
