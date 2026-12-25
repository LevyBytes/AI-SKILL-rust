# s390x substring search: `vec_search_string_cc` and `vec_search_string_until_zero_cc`

Vector facility intrinsics, `std::arch::s390x`. Nightly-only: `stdarch_s390x`.

## `vec_search_string_cc`

```rust
/// Vector Search String
#[target_feature(enable = "vector")]
pub unsafe fn vec_search_string_cc<T: VectorSearchString>(
    a: T,
    b: T,
    c: vector_unsigned_char,
) -> (vector_unsigned_char, i32);
```

## `vec_search_string_until_zero_cc`

```rust
/// Vector Search String Until Zero
#[target_feature(enable = "vector")]
pub unsafe fn vec_search_string_until_zero_cc<T: VectorSearchString>(
    a: T,
    b: T,
    c: vector_unsigned_char,
) -> (vector_unsigned_char, i32);
```

Source: [`vector.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/stdarch/crates/core_arch/src/s390x/vector.rs#L5376).
