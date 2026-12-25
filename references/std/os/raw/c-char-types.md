# `std::os::raw`: `c_char`, `c_schar` and `c_uchar`

## `c_char` type alias

```rust
pub type c_char = c_char;
```

`std::os::raw::c_char`. Stable since 1.1.0. Available with `cfg(true)`.

Equivalent to C's `char` type.

[C's `char` type](https://en.wikipedia.org/wiki/C_data_types#Basic_types) is completely unlike [Rust's `char` type](../../../core/primitive-types/char-type/char-type.md); while Rust's type represents a unicode scalar value, C's `char` type is just an ordinary integer. On modern architectures this type will always be either [`i8`](../../../core/primitive-types/integer-types/signed-types.md) or [`u8`](../../../core/primitive-types/integer-types/unsigned-types.md), as they use byte-addressed memory with 8-bit bytes.

C chars are most commonly used to make C strings. Unlike Rust, where the length of a string is included alongside the string, C strings mark the end of a string with the character `'\0'`. See `CStr` for more information.

## `c_schar` type alias

```rust
pub type c_schar = c_schar;
```

`std::os::raw::c_schar`. Stable since 1.1.0. Available with `cfg(true)`.

Equivalent to C's `signed char` type.

This type will always be [`i8`](../../../core/primitive-types/integer-types/signed-types.md), but is included for completeness. It is defined as being a signed integer the same size as a C `char`.

## `c_uchar` type alias

```rust
pub type c_uchar = c_uchar;
```

`std::os::raw::c_uchar`. Stable since 1.1.0. Available with `cfg(true)`.

Equivalent to C's `unsigned char` type.

This type will always be [`u8`](../../../core/primitive-types/integer-types/unsigned-types.md), but is included for completeness. It is defined as being an unsigned integer the same size as a C `char`.

Source: [`raw`](https://github.com/rust-lang/rust/blob/1.100.1/library/std/src/os/raw/mod.rs#L17).
