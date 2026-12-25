# `bool`: `Default`, `Distribution<bool>`, `AtomicPrimitive` and `DisjointBitOr`

## `Default` for `bool`

```rust
impl Default for bool {
    fn default() -> bool;
}
```

Stable since 1.0.0; const is nightly-only: `const_default`.

Returns the default value of `false`

## Traits implemented by `bool`: I/O and other

```rust
impl DisjointBitOr for bool
impl Distribution<bool> for RangeFull
impl AtomicPrimitive for bool
```

Source: [`default.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/default.rs#L165), [`primitive_docs.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/primitive_docs.rs).
