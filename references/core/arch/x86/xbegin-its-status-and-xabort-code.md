# RTM: `_xbegin` and its status, `_XBEGIN_STARTED`, the `_XABORT_*` flags and `_xabort_code`

## `xbegin`

```rust
/// Specifies the start of a restricted transactional memory (RTM) code region and returns a value
/// indicating status.
///
/// [Intel's documentation](https://software.intel.com/sites/landingpage/IntrinsicsGuide/#text=_xbegin)
#[target_feature(enable = "rtm")]
pub unsafe fn _xbegin() -> u32;
```

RTM intrinsics, `std::arch::x86` and `x86_64`. Nightly-only: `stdarch_x86_rtm`.

## `_XBEGIN_STARTED`

```rust
/// Transaction successfully started.
// Nightly-only: `stdarch_x86_rtm`
pub const _XBEGIN_STARTED: u32 = 4_294_967_295u32;
```

Constants of `std::arch::x86` and `x86_64`. Stable since 1.89.0 unless an entry says otherwise.

## `_XABORT_*` constants

```rust
/// Transaction explicitly aborted with xabort. The parameter passed to xabort is available with
/// `_xabort_code(status)`.
// Nightly-only: `stdarch_x86_rtm`
pub const _XABORT_EXPLICIT: u32 = 1u32;

/// Transaction retry is possible.
// Nightly-only: `stdarch_x86_rtm`
pub const _XABORT_RETRY: u32 = 2u32;

/// Transaction abort due to a memory conflict with another thread.
// Nightly-only: `stdarch_x86_rtm`
pub const _XABORT_CONFLICT: u32 = 4u32;

/// Transaction abort due to the transaction using too much memory.
// Nightly-only: `stdarch_x86_rtm`
pub const _XABORT_CAPACITY: u32 = 8u32;

/// Transaction abort due to a debug trap.
// Nightly-only: `stdarch_x86_rtm`
pub const _XABORT_DEBUG: u32 = 16u32;

/// Transaction abort in a inner nested transaction.
// Nightly-only: `stdarch_x86_rtm`
pub const _XABORT_NESTED: u32 = 32u32;
```

## `xabort_code`

```rust
/// Retrieves the parameter passed to [`_xabort`] when [`_xbegin`]'s status has the
/// `_XABORT_EXPLICIT` flag set.
pub const fn _xabort_code(status: u32) -> u32;
```

RTM intrinsics, `std::arch::x86` and `x86_64`. Nightly-only: `stdarch_x86_rtm`.

Source: [`rtm.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/stdarch/crates/core_arch/src/x86/rtm.rs#L68).
