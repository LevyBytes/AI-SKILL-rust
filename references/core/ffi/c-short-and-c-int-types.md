# `core::ffi`: `c_short`, `c_ushort`, `c_int` and `c_uint`

## `c_short` type alias

```rust
pub type c_short = i16;
```

`std::ffi::c_short`, also `core::ffi::c_short`. Stable since 1.64.0.

Equivalent to C's `signed short` (`short`) type.

This type will almost always be [`i16`](../primitive-types/integer-types/signed-types.md), but may differ on some esoteric systems. The C standard technically only requires that this type be a signed integer with at least 16 bits; some systems may define it as `i32`, for example.

## `c_ushort` type alias

```rust
pub type c_ushort = u16;
```

`std::ffi::c_ushort`, also `core::ffi::c_ushort`. Stable since 1.64.0.

Equivalent to C's `unsigned short` type.

This type will almost always be [`u16`](../primitive-types/integer-types/unsigned-types.md), but may differ on some esoteric systems. The C standard technically only requires that this type be an unsigned integer with the same size as a `short`.

## `c_int` type alias

```rust
pub type c_int = i32;
```

`std::ffi::c_int`, also `core::ffi::c_int`. Stable since 1.64.0. Available with `cfg(true)`.

Equivalent to C's `signed int` (`int`) type.

This type will almost always be [`i32`](../primitive-types/integer-types/signed-types.md), but may differ on some esoteric systems. The C standard technically only requires that this type be a signed integer that is at least the size of a `short`; some systems define it as an [`i16`](../primitive-types/integer-types/signed-types.md), for example.

## `c_uint` type alias

```rust
pub type c_uint = u32;
```

`std::ffi::c_uint`, also `core::ffi::c_uint`. Stable since 1.64.0. Available with `cfg(true)`.

Equivalent to C's `unsigned int` type.

This type will almost always be [`u32`](../primitive-types/integer-types/unsigned-types.md), but may differ on some esoteric systems. The C standard technically only requires that this type be an unsigned integer with the same size as an `int`; some systems define it as a [`u16`](../primitive-types/integer-types/unsigned-types.md), for example.

Source: [`primitives.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/ffi/primitives.rs#L25).
