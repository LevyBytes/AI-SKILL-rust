# RTM: ending, aborting and detecting a transaction with `_xend`, `_xabort` and `_xtest`

RTM intrinsics, `std::arch::x86` and `x86_64`. Nightly-only: `stdarch_x86_rtm`.

## `xend`

```rust
/// Specifies the end of a restricted transactional memory (RTM) code region.
///
/// [Intel's documentation](https://software.intel.com/sites/landingpage/IntrinsicsGuide/#text=_xend)
#[target_feature(enable = "rtm")]
pub unsafe fn _xend();
```

## `xabort`

```rust
/// Forces a restricted transactional memory (RTM) region to abort.
///
/// [Intel's documentation](https://software.intel.com/sites/landingpage/IntrinsicsGuide/#text=_xabort)
#[target_feature(enable = "rtm")]
pub unsafe fn _xabort(const IMM8: u32);
```

## `xtest`

```rust
/// Queries whether the processor is executing in a transactional region identified by restricted
/// transactional memory (RTM) or hardware lock elision (HLE).
///
/// [Intel's documentation](https://software.intel.com/sites/landingpage/IntrinsicsGuide/#text=_xtest)
#[target_feature(enable = "rtm")]
pub unsafe fn _xtest() -> u8;
```

Source: [`rtm.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/stdarch/crates/core_arch/src/x86/rtm.rs#L79).
