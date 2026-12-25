# `DerefMut`: the `deref_mut` method

```rust
fn deref_mut(&mut self) -> &mut Self::Target
```

Required. Stable since 1.0.0; const is nightly-only: `const_convert`.

Mutably dereferences the value.

Source: [`deref.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/ops/deref.rs#L274).
