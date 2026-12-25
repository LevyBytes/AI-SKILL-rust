# `std::thread::ScopedJoinHandle` struct

`std::thread::ScopedJoinHandle`.

```rust
pub struct ScopedJoinHandle<'scope, T>(/* private fields */);
```

Stable since 1.63.0.

An owned permission to join on a scoped thread (block on its termination).

See [`Scope::spawn`](../scope-struct.md#spawn) for details.

## Trait implementations

```rust
impl<'scope, T> Debug for ScopedJoinHandle<'scope, T>
```

Source: [`scoped.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/std/src/thread/scoped.rs#L39).
