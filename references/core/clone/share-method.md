# `Share`: the `share` method

```rust
fn share(&self) -> Self
```

Provided. Nightly-only: `share_trait`.

Creates another alias to the same underlying resource or shared state.

This is equivalent to calling [`Clone::clone`](clone-trait/clone-and-clone-from.md#clone). Use `share` at call
sites to make aliasing intent explicit; implementors define this
operation through [`Clone::clone`](clone-trait/clone-and-clone-from.md#clone), not by overriding this method.

Source: [`clone.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/clone.rs#L389).
