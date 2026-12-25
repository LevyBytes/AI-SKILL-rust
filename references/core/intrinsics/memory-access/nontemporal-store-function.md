# `std::intrinsics::nontemporal_store`: writing past the cache

```rust
pub unsafe fn nontemporal_store<T>(ptr: *mut T, val: T)
```

`std::intrinsics::nontemporal_store`, also `core::intrinsics::nontemporal_store`. Nightly-only: `core_intrinsics`.

Emits a `nontemporal` store, which gives a hint to the CPU that the data should not be held
in cache. Except for performance, this is fully equivalent to `ptr.write(val)`.

Not all architectures provide such an operation. For instance, x86 does not: while `MOVNT`
exists, that operation is *not* equivalent to `ptr.write(val)` (`MOVNT` writes can be reordered
in ways that are not allowed for regular writes).

Source: [`intrinsics`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/intrinsics/mod.rs#L2379).
