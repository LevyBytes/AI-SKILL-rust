# s390x loads and stores: `vec_xl`, `vec_xst`, `vec_load_len`, `vec_store_len`, `vec_load_len_r`, `vec_store_len_r` and `vec_load_bndry`

Vector facility intrinsics, `std::arch::s390x`. Nightly-only: `stdarch_s390x`.

## `vec_xl`

```rust
/// Vector Load
#[target_feature(enable = "vector")]
pub unsafe fn vec_xl<T: VectorLoad>(offset: isize, ptr: *const T::ElementType) -> T;
```

## `vec_xst`

```rust
/// Vector Store
#[target_feature(enable = "vector")]
pub unsafe fn vec_xst<T: VectorStore>(vector: T, offset: isize, ptr: *mut T::ElementType);
```

## `vec_load_len`

```rust
/// Vector Load with Length
#[target_feature(enable = "vector")]
pub unsafe fn vec_load_len<T: VectorLoad>(
    ptr: *const T::ElementType,
    byte_count: u32,
) -> T;
```

## `vec_store_len`

```rust
/// Vector Store with Length
#[target_feature(enable = "vector")]
pub unsafe fn vec_store_len<T: VectorStore>(
    vector: T,
    ptr: *mut T::ElementType,
    byte_count: u32,
);
```

## `vec_load_len_r`

```rust
/// Vector Load Rightmost with Length
#[target_feature(enable = "vector-packed-decimal")]
pub unsafe fn vec_load_len_r(ptr: *const u8, byte_count: u32) -> vector_unsigned_char;
```

## `vec_store_len_r`

```rust
/// Vector Store Rightmost with Length
#[target_feature(enable = "vector-packed-decimal")]
pub unsafe fn vec_store_len_r(vector: vector_unsigned_char, ptr: *mut u8, byte_count: u32);
```

## `vec_load_bndry`

```rust
/// Vector Load to Block Boundary
#[target_feature(enable = "vector")]
pub unsafe fn vec_load_bndry<T: VectorLoad, const BLOCK_BOUNDARY: u16>(
    ptr: *const T::ElementType,
) -> MaybeUninit<T>;
```

Source: [`vector.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/stdarch/crates/core_arch/src/s390x/vector.rs#L5044).
