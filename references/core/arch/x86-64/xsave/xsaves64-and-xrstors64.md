# XSAVE: state components of the `IA32_XSS` MSR with `_xsaves64` and `_xrstors64`

XSAVE intrinsics, `std::arch::x86_64`. Stable since 1.27.0.

## `xsaves64`

```rust
/// Performs a full or partial save of the enabled processor states to memory at
/// `mem_addr`
///
/// `xsaves` differs from xsave in that it can save state components
/// corresponding to bits set in `IA32_XSS` `MSR` and that it may use the
/// modified optimization. State is saved based on bits `[62:0]` in `save_mask`
/// and `XCR0`. `mem_addr` must be aligned on a 64-byte boundary.
///
/// [Intel's documentation](https://www.intel.com/content/www/us/en/docs/intrinsics-guide/index.html#text=_xsaves64)
#[target_feature(enable = "xsave,xsaves")]
pub unsafe fn _xsaves64(mem_addr: *mut u8, save_mask: u64);
```

## `xrstors64`

```rust
/// Performs a full or partial restore of the enabled processor states using the
/// state information stored in memory at `mem_addr`.
///
/// `xrstors` differs from `xrstor` in that it can restore state components
/// corresponding to bits set in the `IA32_XSS` `MSR`; `xrstors` cannot restore
/// from an `xsave` area in which the extended region is in the standard form.
/// State is restored based on bits `[62:0]` in `rs_mask`, `XCR0`, and
/// `mem_addr.HEADER.XSTATE_BV`. `mem_addr` must be aligned on a 64-byte
/// boundary.
///
/// [Intel's documentation](https://www.intel.com/content/www/us/en/docs/intrinsics-guide/index.html#text=_xrstors64)
#[target_feature(enable = "xsave,xsaves")]
pub unsafe fn _xrstors64(mem_addr: *const u8, rs_mask: u64);
```

Source: [`xsave.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/stdarch/crates/core_arch/src/x86_64/xsave.rs#L104).
