# `Drain`: `allocator`

```rust
#[must_use]
pub fn allocator(&self) -> &A
```

`impl<'a, T, A: Allocator> Drain<'a, T, A>`. Nightly-only: `allocator_ext`.

Returns a reference to the underlying allocator.

Source: [`drain.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/alloc/src/vec/drain.rs#L64).
