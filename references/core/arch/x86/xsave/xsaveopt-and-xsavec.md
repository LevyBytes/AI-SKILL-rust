# XSAVE: optimized and compacted saves with `_xsaveopt` and `_xsavec`

XSAVE intrinsics, `std::arch::x86` and `x86_64`. Stable since 1.27.0.

## `xsaveopt`

```rust
/// Performs a full or partial save of the enabled processor states to memory at
/// `mem_addr`.
///
/// State is saved based on bits `[62:0]` in `save_mask` and `XCR0`.
/// `mem_addr` must be aligned on a 64-byte boundary. The hardware may optimize
/// the manner in which data is saved. The performance of this instruction will
/// be equal to or better than using the `XSAVE` instruction.
///
/// [Intel's documentation](https://www.intel.com/content/www/us/en/docs/intrinsics-guide/index.html#text=_xsaveopt)
#[target_feature(enable = "xsave,xsaveopt")]
pub unsafe fn _xsaveopt(mem_addr: *mut u8, save_mask: u64);
```

## `xsavec`

```rust
/// Performs a full or partial save of the enabled processor states to memory
/// at `mem_addr`.
///
/// `xsavec` differs from `xsave` in that it uses compaction and that it may
/// use init optimization. State is saved based on bits `[62:0]` in `save_mask`
/// and `XCR0`. `mem_addr` must be aligned on a 64-byte boundary.
///
/// [Intel's documentation](https://www.intel.com/content/www/us/en/docs/intrinsics-guide/index.html#text=_xsavec)
#[target_feature(enable = "xsave,xsavec")]
pub unsafe fn _xsavec(mem_addr: *mut u8, save_mask: u64);
```

Source: [`xsave.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/stdarch/crates/core_arch/src/x86/xsave.rs#L106).
