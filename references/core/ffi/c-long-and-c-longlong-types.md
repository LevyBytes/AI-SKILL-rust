# `core::ffi`: `c_long`, `c_ulong`, `c_longlong` and `c_ulonglong`

## `c_long` type alias

```rust
pub type c_long = i32;
```

`std::ffi::c_long`, also `core::ffi::c_long`. Stable since 1.64.0. Available with `cfg(true)`.

Equivalent to C's `signed long` (`long`) type.

This type will always be [`i32`](../primitive-types/integer-types/signed-types.md) or [`i64`](../primitive-types/integer-types/signed-types.md). Most notably, many Linux-based systems assume an `i64`, but Windows assumes `i32`. The C standard technically only requires that this type be a signed integer that is at least 32 bits and at least the size of an [`int`](c-short-and-c-int-types.md), although in practice, no system would have a `long` that is neither an `i32` nor `i64`.

## `c_ulong` type alias

```rust
pub type c_ulong = u32;
```

`std::ffi::c_ulong`, also `core::ffi::c_ulong`. Stable since 1.64.0. Available with `cfg(true)`.

Equivalent to C's `unsigned long` type.

This type will always be [`u32`](../primitive-types/integer-types/unsigned-types.md) or [`u64`](../primitive-types/integer-types/unsigned-types.md). Most notably, many Linux-based systems assume a `u64`, but Windows assumes `u32`. The C standard technically only requires that this type be an unsigned integer with the size of a `long`, although in practice, no system would have a `ulong` that is neither a `u32` nor `u64`.

## `c_longlong` type alias

```rust
pub type c_longlong = i64;
```

`std::ffi::c_longlong`, also `core::ffi::c_longlong`. Stable since 1.64.0.

Equivalent to C's `signed long long` (`long long`) type.

This type will almost always be [`i64`](../primitive-types/integer-types/signed-types.md), but may differ on some systems. The C standard technically only requires that this type be a signed integer that is at least 64 bits and at least the size of a `long`, although in practice, no system would have a `long long` that is not an `i64`, as most systems do not have a standardised [`i128`](../primitive-types/integer-types/c-abi-compatibility.md) type.

## `c_ulonglong` type alias

```rust
pub type c_ulonglong = u64;
```

`std::ffi::c_ulonglong`, also `core::ffi::c_ulonglong`. Stable since 1.64.0.

Equivalent to C's `unsigned long long` type.

This type will almost always be [`u64`](../primitive-types/integer-types/unsigned-types.md), but may differ on some systems. The C standard technically only requires that this type be an unsigned integer with the size of a `long long`, although in practice, no system would have a `long long` that is not a `u64`, as most systems do not have a standardised [`u128`](../primitive-types/integer-types/unsigned-types.md) type.

Source: [`primitives.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/ffi/primitives.rs#L31).
