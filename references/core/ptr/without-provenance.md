# `std::ptr`: `without_provenance` and `without_provenance_mut`

## `without_provenance`

```rust
#[must_use]
pub const fn without_provenance<T>(addr: usize) -> *const T
```

`std::ptr::without_provenance`, also `core::ptr::without_provenance`. Stable since 1.84.0; const since 1.84.0.

Creates a pointer with the given address and no [provenance](provenance.md#provenance).

This is equivalent to `ptr::null().with_addr(addr)`.

Without provenance, this pointer is not associated with any actual allocation. Such a
no-provenance pointer may be used for zero-sized memory accesses (if suitably aligned), but
non-zero-sized memory accesses with a no-provenance pointer are UB. No-provenance pointers are
little more than a `usize` address in disguise.

This is different from `addr as *const T`, which creates a pointer that picks up a previously
exposed provenance. See [`with_exposed_provenance`](with-exposed-provenance.md#with_exposed_provenance) for more details on that operation.

This is a [Strict Provenance](strict-provenance.md#strict-provenance) API.

## `without_provenance_mut`

```rust
#[must_use]
pub const fn without_provenance_mut<T>(addr: usize) -> *mut T
```

`std::ptr::without_provenance_mut`, also `core::ptr::without_provenance_mut`. Stable since 1.84.0; const since 1.84.0.

Creates a pointer with the given address and no [provenance](provenance.md#provenance).

This is equivalent to `ptr::null_mut().with_addr(addr)`.

Without provenance, this pointer is not associated with any actual allocation. Such a
no-provenance pointer may be used for zero-sized memory accesses (if suitably aligned), but
non-zero-sized memory accesses with a no-provenance pointer are UB. No-provenance pointers are
little more than a `usize` address in disguise.

This is different from `addr as *mut T`, which creates a pointer that picks up a previously
exposed provenance. See [`with_exposed_provenance_mut`](with-exposed-provenance.md#with_exposed_provenance_mut) for more details on that operation.

This is a [Strict Provenance](strict-provenance.md#strict-provenance) API.

Source: [`ptr`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/ptr/mod.rs#L924).
