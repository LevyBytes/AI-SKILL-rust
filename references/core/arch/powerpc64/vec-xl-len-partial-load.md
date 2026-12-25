# PowerPC64 load of a given number of bytes: `vec_xl_len`

VSX intrinsics, `std::arch::powerpc64`. Nightly-only: `stdarch_powerpc`.

## `vec_xl_len`

```rust
/// Vector Load with Length
///
/// ## Purpose
/// Loads a vector of a specified byte length.
///
/// ## Result value
/// Loads the number of bytes specified by b from the address specified in a.
/// Initializes elements in order from the byte stream (as defined by the endianness of the
/// target). Any bytes of elements that cannot be initialized from the number of loaded bytes have
/// a zero value.
///
/// Between 0 and 16 bytes, inclusive, will be loaded. The length is specified by the
/// least-significant byte of b, as min (b mod 256, 16). The behavior is undefined if the length
/// argument is outside of the range 0–255, or if it is not a multiple of the vector element size.
///
/// ## Notes
/// vec_xl_len should not be used to load from cache-inhibited memory.
#[target_feature(enable = "power9-vector")]
pub unsafe fn vec_xl_len<T>(p: T, len: usize) -> <T as VectorXloads>::Result
where
    T: VectorXloads,;
```

Source: [`vsx.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/stdarch/crates/core_arch/src/powerpc64/vsx.rs#L122).
