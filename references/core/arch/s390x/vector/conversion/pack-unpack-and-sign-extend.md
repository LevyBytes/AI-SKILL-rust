# s390x lane width: `vec_pack`, `vec_packs`, `vec_packsu`, `vec_unpackh`, `vec_unpackl` and `vec_extend_s64`

Vector facility intrinsics, `std::arch::s390x`. Nightly-only: `stdarch_s390x`.

## `vec_pack`

```rust
/// Vector Pack
#[target_feature(enable = "vector")]
pub unsafe fn vec_pack<T: VectorPack<U>, U>(a: T, b: U) -> T::Result;
```

## `vec_packs`

```rust
/// Vector Pack Saturated
#[target_feature(enable = "vector")]
pub unsafe fn vec_packs<T: VectorPacks<U>, U>(a: T, b: U) -> T::Result;
```

## `vec_packs_cc`

```rust
/// Vector Pack Saturated Condition Code
#[target_feature(enable = "vector")]
pub unsafe fn vec_packs_cc<T: VectorPacksCC>(a: T, b: T) -> (T::Result, i32);
```

## `vec_packsu`

```rust
/// Vector Pack Saturated Unsigned
#[target_feature(enable = "vector")]
pub unsafe fn vec_packsu<T: VectorPacksu<U>, U>(a: T, b: U) -> T::Result;
```

## `vec_packsu_cc`

```rust
/// Vector Pack Saturated Unsigned Condition Code
#[target_feature(enable = "vector")]
pub unsafe fn vec_packsu_cc<T: VectorPacksuCC>(a: T, b: T) -> (T::Result, i32);
```

## `vec_unpackh`

```rust
/// Vector Unpack High
#[target_feature(enable = "vector")]
pub unsafe fn vec_unpackh<T: VectorUnpackh>(a: T) -> <T as VectorUnpackh>::Result;
```

## `vec_unpackl`

```rust
/// Vector Unpack Low
#[target_feature(enable = "vector")]
pub unsafe fn vec_unpackl<T: VectorUnpackl>(a: T) -> <T as VectorUnpackl>::Result;
```

## `vec_extend_s64`

```rust
/// Vector Sign Extend to Doubleword
#[target_feature(enable = "vector")]
pub unsafe fn vec_extend_s64(a: impl VectorExtendSigned64) -> vector_signed_long_long;
```

Source: [`vector.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/stdarch/crates/core_arch/src/s390x/vector.rs#L4619).
