# `std::hint::prefetch_read_instruction` function

```rust
pub const fn prefetch_read_instruction<T>(ptr: *const T, locality: Locality)
```

`std::hint::prefetch_read_instruction`, also `core::hint::prefetch_read_instruction`. Nightly-only: `hint_prefetch`.

Prefetch the cache line containing `ptr` into the instruction cache for a future read.

A strategically placed prefetch can reduce cache miss latency if the instructions are
accessed soon after, but may also increase bandwidth usage or evict other cache lines.

A prefetch is a *hint*, and may be ignored on certain targets or by the hardware.

Passing a dangling or invalid pointer is permitted: the memory will not
actually be dereferenced, and no faults are raised.

Source: [`hint.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/hint.rs#L1024).
