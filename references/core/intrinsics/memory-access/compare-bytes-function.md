# `std::intrinsics::compare_bytes`: `memcmp`

```rust
pub const unsafe fn compare_bytes(left: *const u8, right: *const u8, bytes: usize) -> i32
```

`std::intrinsics::compare_bytes`, also `core::intrinsics::compare_bytes`. Nightly-only: `core_intrinsics`; const is nightly-only: `const_cmp`.

Lexicographically compare `[left, left + bytes)` and `[right, right + bytes)`
as unsigned bytes, returning negative if `left` is less, zero if all the
bytes match, or positive if `left` is greater.

This underlies things like `<[u8]>::cmp`, and will usually lower to `memcmp`.

## Safety

`left` and `right` must each be [valid](../../ptr/ptr-module-validity-and-alignment.md#safety) for reads of `bytes` bytes.

Note that this applies to the whole range, not just until the first byte
that differs.  That allows optimizations that can read in large chunks.

Source: [`intrinsics`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/intrinsics/mod.rs#L2450).
