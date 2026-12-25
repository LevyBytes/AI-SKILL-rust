# PowerPC vector types: `vector_signed_char` to `vector_double`

Vector and register types of `std::arch::powerpc` and `powerpc64`. Nightly-only: `stdarch_powerpc`.

## `vector_signed_char` to `vector_unsigned_int`

```rust
/// PowerPC-specific 128-bit wide vector of sixteen packed `i8`
#[repr(simd)]
pub struct vector_signed_char(/* private fields */);
// Implements Copy, Clone, Debug

/// PowerPC-specific 128-bit wide vector of sixteen packed `u8`
#[repr(simd)]
pub struct vector_unsigned_char(/* private fields */);
// Implements Copy, Clone, Debug

/// PowerPC-specific 128-bit wide vector mask of sixteen packed elements
#[repr(simd)]
pub struct vector_bool_char(/* private fields */);
// Implements Copy, Clone, Debug

/// PowerPC-specific 128-bit wide vector of eight packed `i16`
#[repr(simd)]
pub struct vector_signed_short(/* private fields */);
// Implements Copy, Clone, Debug

/// PowerPC-specific 128-bit wide vector of eight packed `u16`
#[repr(simd)]
pub struct vector_unsigned_short(/* private fields */);
// Implements Copy, Clone, Debug

/// PowerPC-specific 128-bit wide vector mask of eight packed elements
#[repr(simd)]
pub struct vector_bool_short(/* private fields */);
// Implements Copy, Clone, Debug

/// PowerPC-specific 128-bit wide vector of four packed `i32`
#[repr(simd)]
pub struct vector_signed_int(/* private fields */);
// Implements Copy, Clone, Debug

/// PowerPC-specific 128-bit wide vector of four packed `u32`
#[repr(simd)]
pub struct vector_unsigned_int(/* private fields */);
// Implements Copy, Clone, Debug
```

## `vector_bool_int` to `vector_double`

```rust
/// PowerPC-specific 128-bit wide vector mask of four packed elements
#[repr(simd)]
pub struct vector_bool_int(/* private fields */);
// Implements Copy, Clone, Debug

/// PowerPC-specific 128-bit wide vector of four packed `f32`
#[repr(simd)]
pub struct vector_float(/* private fields */);
// Implements Copy, Clone, Debug

/// PowerPC-specific 128-bit wide vector of two packed `i64`
#[repr(simd)]
pub struct vector_signed_long(/* private fields */);
// Implements Copy, Clone, Debug

/// PowerPC-specific 128-bit wide vector of two packed `u64`
#[repr(simd)]
pub struct vector_unsigned_long(/* private fields */);
// Implements Copy, Clone, Debug

/// PowerPC-specific 128-bit wide vector mask of two `i64`
#[repr(simd)]
pub struct vector_bool_long(/* private fields */);
// Implements Copy, Clone, Debug

/// PowerPC-specific 128-bit wide vector of two packed `f64`
#[repr(simd)]
pub struct vector_double(/* private fields */);
// Implements Copy, Clone, Debug
```

Source: [`altivec.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/stdarch/crates/core_arch/src/powerpc/altivec.rs#L23).
