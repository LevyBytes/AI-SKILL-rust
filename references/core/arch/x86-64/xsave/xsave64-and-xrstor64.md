# XSAVE: saving and restoring state with `_xsave64` and `_xrstor64`

XSAVE intrinsics, `std::arch::x86_64`. Stable since 1.27.0.

## `xsave64`

```rust
/// Performs a full or partial save of the enabled processor states to memory at
/// `mem_addr`.
///
/// State is saved based on bits `[62:0]` in `save_mask` and XCR0.
/// `mem_addr` must be aligned on a 64-byte boundary.
///
/// The format of the XSAVE area is detailed in Section 13.4, “XSAVE Area,” of
/// Intel® 64 and IA-32 Architectures Software Developer’s Manual, Volume 1.
///
/// [Intel's documentation](https://www.intel.com/content/www/us/en/docs/intrinsics-guide/index.html#text=_xsave64)
#[target_feature(enable = "xsave")]
pub unsafe fn _xsave64(mem_addr: *mut u8, save_mask: u64);
```

## `xrstor64`

```rust
/// Performs a full or partial restore of the enabled processor states using
/// the state information stored in memory at `mem_addr`.
///
/// State is restored based on bits `[62:0]` in `rs_mask`, `XCR0`, and
/// `mem_addr.HEADER.XSTATE_BV`. `mem_addr` must be aligned on a 64-byte
/// boundary.
///
/// [Intel's documentation](https://www.intel.com/content/www/us/en/docs/intrinsics-guide/index.html#text=_xrstor64)
#[target_feature(enable = "xsave")]
pub unsafe fn _xrstor64(mem_addr: *const u8, rs_mask: u64);
```

Source: [`xsave.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/stdarch/crates/core_arch/src/x86_64/xsave.rs#L38).
