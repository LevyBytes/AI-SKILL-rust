# `Cow` implementations of `Default`

```rust
impl<B> Default for Cow<'_, B> where B: ToOwned<Owned: Default> + ?Sized {
    fn default() -> Self;
}
```

Stable since 1.11.0.

Creates an owned Cow<'a, B> with the default value for the contained owned value.

Source: [`borrow.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/alloc/src/borrow.rs#L434).
