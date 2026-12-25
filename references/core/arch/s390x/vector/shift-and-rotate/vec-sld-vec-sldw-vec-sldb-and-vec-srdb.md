# s390x shifts of two joined vectors: `vec_sld`, `vec_sldw`, `vec_sldb` and `vec_srdb`

Vector facility intrinsics, `std::arch::s390x`. Nightly-only: `stdarch_s390x`.

## `vec_sld`

```rust
/// Vector Shift Left Double by Byte
#[target_feature(enable = "vector")]
pub unsafe fn vec_sld<T: VectorSld, const C: u32>(a: T, b: T) -> T;
```

## `vec_sldw`

```rust
/// Vector Shift Left Double by Word
#[target_feature(enable = "vector")]
pub unsafe fn vec_sldw<T: VectorSld, const C: u32>(a: T, b: T) -> T;
```

## `vec_sldb`

```rust
/// Vector Shift Left Double by Bit
#[target_feature(enable = "vector-enhancements-2")]
pub unsafe fn vec_sldb<T: VectorSld, const C: u32>(a: T, b: T) -> T;
```

## `vec_srdb`

```rust
/// Vector Shift Right Double by Bit
#[target_feature(enable = "vector-enhancements-2")]
pub unsafe fn vec_srdb<T: VectorSrdb, const C: u32>(a: T, b: T) -> T;
```

Source: [`vector.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/stdarch/crates/core_arch/src/s390x/vector.rs#L5501).
