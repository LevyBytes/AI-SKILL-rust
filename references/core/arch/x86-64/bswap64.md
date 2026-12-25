# Reversing byte order with `_bswap64`

BSWAP intrinsics, `std::arch::x86_64`. Stable since 1.27.0; const is nightly-only: `stdarch_const_x86`.

## `bswap64`

```rust
/// Returns an integer with the reversed byte order of x
///
/// [Intel's documentation](https://www.intel.com/content/www/us/en/docs/intrinsics-guide/index.html#text=_bswap64)
pub fn _bswap64(x: i64) -> i64;
```

Source: [`bswap.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/stdarch/crates/core_arch/src/x86_64/bswap.rs#L15).
