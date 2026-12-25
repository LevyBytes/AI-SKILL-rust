# AArch64 MTE `__arm_mte_set_tag` and `__arm_mte_get_tag`: allocation tags in memory

Memory tagging intrinsics, `std::arch::aarch64`. Nightly-only: `stdarch_aarch64_mte`.

## `__arm_mte_set_tag`

```rust
/// Store an allocation tag for the 16-byte granule of memory.
///
/// `tag_address`: A pointer containing an address and a logical tag, which
///                must be 16-byte aligned.
///
/// SAFETY: `tag_address` must be 16-byte aligned. The tag will apply to the
/// entire 16-byte memory granule.
#[target_feature(enable = "mte")]
pub unsafe fn __arm_mte_set_tag<T>(tag_address: *const T);
```

## `__arm_mte_get_tag`

```rust
/// Load an allocation tag from memory, returning a new pointer with the
/// corresponding logical tag.
///
/// `address`: A pointer containing an address from which allocation tag memory
///            is read. This does not need to be 16-byte aligned.
#[target_feature(enable = "mte")]
pub unsafe fn __arm_mte_get_tag<T>(address: *const T) -> *const T;
```

Source: [`mte.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/stdarch/crates/core_arch/src/aarch64/mte.rs#L82).
