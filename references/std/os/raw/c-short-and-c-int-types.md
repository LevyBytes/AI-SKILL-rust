# `std::os::raw`: `c_short`, `c_ushort`, `c_int` and `c_uint`

## `c_short` type alias

```rust
pub type c_short = c_short;
```

`std::os::raw::c_short`. Stable since 1.1.0. Available with `cfg(true)`.

Equivalent to C's `signed short` (`short`) type.

This type will almost always be [`i16`](../../../core/primitive-types/integer-types/signed-types.md), but may differ on some esoteric systems. The C standard technically only requires that this type be a signed integer with at least 16 bits; some systems may define it as `i32`, for example.

## `c_ushort` type alias

```rust
pub type c_ushort = c_ushort;
```

`std::os::raw::c_ushort`. Stable since 1.1.0. Available with `cfg(true)`.

Equivalent to C's `unsigned short` type.

This type will almost always be [`u16`](../../../core/primitive-types/integer-types/unsigned-types.md), but may differ on some esoteric systems. The C standard technically only requires that this type be an unsigned integer with the same size as a `short`.

## `c_int` type alias

```rust
pub type c_int = c_int;
```

`std::os::raw::c_int`. Stable since 1.1.0. Available with `cfg(true)`.

Equivalent to C's `signed int` (`int`) type.

This type will almost always be [`i32`](../../../core/primitive-types/integer-types/signed-types.md), but may differ on some esoteric systems. The C standard technically only requires that this type be a signed integer that is at least the size of a `short`; some systems define it as an [`i16`](../../../core/primitive-types/integer-types/signed-types.md), for example.

## `c_uint` type alias

```rust
pub type c_uint = c_uint;
```

`std::os::raw::c_uint`. Stable since 1.1.0. Available with `cfg(true)`.

Equivalent to C's `unsigned int` type.

This type will almost always be [`u32`](../../../core/primitive-types/integer-types/unsigned-types.md), but may differ on some esoteric systems. The C standard technically only requires that this type be an unsigned integer with the same size as an `int`; some systems define it as a [`u16`](../../../core/primitive-types/integer-types/unsigned-types.md), for example.

Source: [`raw`](https://github.com/rust-lang/rust/blob/1.100.1/library/std/src/os/raw/mod.rs#L17).
