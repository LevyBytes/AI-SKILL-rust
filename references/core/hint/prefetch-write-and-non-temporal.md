# `prefetch_write` and `prefetch_write_non_temporal`

## `prefetch_write`

```rust
pub const fn prefetch_write<T>(ptr: *mut T, locality: Locality)
```

`std::hint::prefetch_write`, also `core::hint::prefetch_write`. Nightly-only: `hint_prefetch`.

Prefetch the cache line containing `ptr` for a future write.

A strategically placed prefetch can reduce cache miss latency if the data is accessed
soon after, but may also increase bandwidth usage or evict other cache lines.

A prefetch is a *hint*, and may be ignored on certain targets or by the hardware.

Passing a dangling or invalid pointer is permitted: the memory will not
actually be dereferenced, and no faults are raised.

## `prefetch_write_non_temporal`

```rust
pub const fn prefetch_write_non_temporal<T>(ptr: *const T, locality: Locality)
```

`std::hint::prefetch_write_non_temporal`, also `core::hint::prefetch_write_non_temporal`. Nightly-only: `hint_prefetch`.

Prefetch the cache line containing `ptr` for a single future write, but attempt to avoid
polluting the cache.

A strategically placed prefetch can reduce cache miss latency if the data is accessed
soon after, but may also increase bandwidth usage or evict other cache lines.

A prefetch is a *hint*, and may be ignored on certain targets or by the hardware.

Passing a dangling or invalid pointer is permitted: the memory will not
actually be dereferenced, and no faults are raised.

Source: [`hint.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/hint.rs#L987).
