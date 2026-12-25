# `BuildHasher`: the `build_hasher` method

```rust
fn build_hasher(&self) -> Self::Hasher
```

Required. Stable since 1.7.0.

Creates a new hasher.

Each call to `build_hasher` on the same instance should produce identical
[`Hasher`](../hasher-trait/hasher-trait.md)s.

## Examples

```rust
use std::hash::{BuildHasher, RandomState};

let s = RandomState::new();
let new_s = s.build_hasher();
```

Source: [`hash`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/hash/mod.rs#L656).
