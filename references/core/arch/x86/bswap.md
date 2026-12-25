# Reversing byte order with `_bswap`

BSWAP intrinsics, `std::arch::x86` and `x86_64`. Stable since 1.27.0; const is nightly-only: `stdarch_const_x86`.

## `bswap`

```rust
/// Returns an integer with the reversed byte order of x
///
/// [Intel's documentation](https://www.intel.com/content/www/us/en/docs/intrinsics-guide/index.html#text=_bswap)
pub fn _bswap(x: i32) -> i32;
```

Source: [`bswap.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/stdarch/crates/core_arch/src/x86/bswap.rs#L14).
