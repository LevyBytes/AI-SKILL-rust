# XSAVE: extended control registers with `_xgetbv`, `_xsetbv` and `_XCR_XFEATURE_ENABLED_MASK`

## `xgetbv`

```rust
/// Reads the contents of the extended control register `XCR`
/// specified in `xcr_no`.
///
/// [Intel's documentation](https://www.intel.com/content/www/us/en/docs/intrinsics-guide/index.html#text=_xgetbv)
#[target_feature(enable = "xsave")]
pub unsafe fn _xgetbv(xcr_no: u32) -> u64;
```

XSAVE intrinsics, `std::arch::x86` and `x86_64`. Stable since 1.27.0.

## `xsetbv`

```rust
/// Copies 64-bits from `val` to the extended control register (`XCR`) specified
/// by `a`.
///
/// Currently only `XFEATURE_ENABLED_MASK` `XCR` is supported.
///
/// [Intel's documentation](https://www.intel.com/content/www/us/en/docs/intrinsics-guide/index.html#text=_xsetbv)
#[target_feature(enable = "xsave")]
pub unsafe fn _xsetbv(a: u32, val: u64);
```

## `_XCR_XFEATURE_ENABLED_MASK`

```rust
/// `XFEATURE_ENABLED_MASK` for `XCR`
///
/// This intrinsic maps to `XSETBV` instruction.
// Stable since 1.27.0
pub const _XCR_XFEATURE_ENABLED_MASK: u32 = 0;
```

Constants of `std::arch::x86` and `x86_64`. Stable since 1.89.0 unless an entry says otherwise.

Source: [`xsave.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/stdarch/crates/core_arch/src/x86/xsave.rs#L89).
