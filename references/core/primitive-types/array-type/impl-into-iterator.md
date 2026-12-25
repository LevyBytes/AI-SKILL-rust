# `array`: `IntoIterator` by value

```rust
impl<T, const N: usize> IntoIterator for [T; N] {
    fn into_iter(self) -> Self::IntoIter;
}
```

Stable since 1.53.0.

Creates a consuming iterator, that is, one that moves each value out of
the array (from start to end).

The array cannot be used after calling this unless `T` implements
`Copy`, so the whole array is copied.

Arrays have special behavior when calling `.into_iter()` prior to the
2021 edition -- see the [array](array-type.md) Editions section for more information.

Source: [`iter.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/array/iter.rs#L44).
