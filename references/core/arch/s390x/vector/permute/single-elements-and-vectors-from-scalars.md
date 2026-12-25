# s390x single elements: `vec_extract`, `vec_insert`, `vec_promote`, `vec_insert_and_zero`, `vec_load_pair` and `vec_gather_element`

Vector facility intrinsics, `std::arch::s390x`. Nightly-only: `stdarch_s390x`.

## `vec_extract`

```rust
/// Vector Extract
#[target_feature(enable = "vector")]
pub unsafe fn vec_extract<T: VectorExtract>(a: T, b: i32) -> T::ElementType;
```

## `vec_insert`

```rust
/// Vector Insert
#[target_feature(enable = "vector")]
pub unsafe fn vec_insert<T: VectorInsert>(a: T::ElementType, b: T, c: i32) -> T;
```

## `vec_insert_and_zero`

```rust
/// Vector Insert and Zero
#[target_feature(enable = "vector")]
pub unsafe fn vec_insert_and_zero<T: VectorInsertAndZero>(a: *const T::ElementType) -> T;
```

## `vec_promote`

```rust
/// Vector Promote
#[target_feature(enable = "vector")]
pub unsafe fn vec_promote<T: VectorPromote>(a: T::ElementType, b: i32) -> MaybeUninit<T>;
```

## `vec_load_pair`

```rust
/// Vector Load Pair
#[target_feature(enable = "vector")]
pub unsafe fn vec_load_pair<T: VectorLoadPair>(a: T::ElementType, b: T::ElementType) -> T;
```

## `vec_gather_element`

```rust
/// Vector Gather Element
#[target_feature(enable = "vector")]
pub unsafe fn vec_gather_element<T: VectorGatherElement, const D: u32>(
    a: T,
    b: T::Offset,
    c: *const T::Element,
) -> T;
```

Source: [`vector.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/stdarch/crates/core_arch/src/s390x/vector.rs#L5940).
