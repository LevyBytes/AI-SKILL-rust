# Vtable intrinsics: `vtable_size` and `vtable_align`

## `vtable_size`

```rust
pub unsafe fn vtable_size(ptr: *const ()) -> usize
```

`std::intrinsics::vtable_size`, also `core::intrinsics::vtable_size`. Nightly-only: `core_intrinsics`.

The intrinsic will return the size stored in that vtable.

### Safety

`ptr` must point to a vtable.

## `vtable_align`

```rust
pub unsafe fn vtable_align(ptr: *const ()) -> usize
```

`std::intrinsics::vtable_align`, also `core::intrinsics::vtable_align`. Nightly-only: `core_intrinsics`.

The intrinsic will return the alignment stored in that vtable.

### Safety

`ptr` must point to a vtable.

Source: [`intrinsics`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/intrinsics/mod.rs#L2857).
