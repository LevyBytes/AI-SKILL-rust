# `Saturating`: `Sum` over iterators of `u64`, `u128` and `usize`

## `Sum` for `Saturating<u64>`

```rust
impl Sum for Saturating<u64>
```

Stable since 1.91.0.

The short-circuiting behavior of this implementation is unspecified. If you care about short-circuiting, use [`Iterator::fold`](../../iter/iterator-trait/folding/fold-and-note-to-implementors.md) directly.

## `Sum<&'a Saturating<u64>>` for `Saturating<u64>`

```rust
impl<'a> Sum<&'a Saturating<u64>> for Saturating<u64>
```

Stable since 1.91.0.

The short-circuiting behavior of this implementation is unspecified. If you care about short-circuiting, use [`Iterator::fold`](../../iter/iterator-trait/folding/fold-and-note-to-implementors.md) directly.

## `Sum` for `Saturating<u128>`

```rust
impl Sum for Saturating<u128>
```

Stable since 1.91.0.

The short-circuiting behavior of this implementation is unspecified. If you care about short-circuiting, use [`Iterator::fold`](../../iter/iterator-trait/folding/fold-and-note-to-implementors.md) directly.

## `Sum<&'a Saturating<u128>>` for `Saturating<u128>`

```rust
impl<'a> Sum<&'a Saturating<u128>> for Saturating<u128>
```

Stable since 1.91.0.

The short-circuiting behavior of this implementation is unspecified. If you care about short-circuiting, use [`Iterator::fold`](../../iter/iterator-trait/folding/fold-and-note-to-implementors.md) directly.

## `Sum` for `Saturating<usize>`

```rust
impl Sum for Saturating<usize>
```

Stable since 1.91.0.

The short-circuiting behavior of this implementation is unspecified. If you care about short-circuiting, use [`Iterator::fold`](../../iter/iterator-trait/folding/fold-and-note-to-implementors.md) directly.

## `Sum<&'a Saturating<usize>>` for `Saturating<usize>`

```rust
impl<'a> Sum<&'a Saturating<usize>> for Saturating<usize>
```

Stable since 1.91.0.

The short-circuiting behavior of this implementation is unspecified. If you care about short-circuiting, use [`Iterator::fold`](../../iter/iterator-trait/folding/fold-and-note-to-implementors.md) directly.

Source: [`accum.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/iter/traits/accum.rs#L207).
