# `Saturating`: `Sum` over iterators of `u8`, `u16` and `u32`

## `Sum` for `Saturating<u8>`

```rust
impl Sum for Saturating<u8>
```

Stable since 1.91.0.

The short-circuiting behavior of this implementation is unspecified. If you care about short-circuiting, use [`Iterator::fold`](../../iter/iterator-trait/folding/fold-and-note-to-implementors.md) directly.

## `Sum<&'a Saturating<u8>>` for `Saturating<u8>`

```rust
impl<'a> Sum<&'a Saturating<u8>> for Saturating<u8>
```

Stable since 1.91.0.

The short-circuiting behavior of this implementation is unspecified. If you care about short-circuiting, use [`Iterator::fold`](../../iter/iterator-trait/folding/fold-and-note-to-implementors.md) directly.

## `Sum` for `Saturating<u16>`

```rust
impl Sum for Saturating<u16>
```

Stable since 1.91.0.

The short-circuiting behavior of this implementation is unspecified. If you care about short-circuiting, use [`Iterator::fold`](../../iter/iterator-trait/folding/fold-and-note-to-implementors.md) directly.

## `Sum<&'a Saturating<u16>>` for `Saturating<u16>`

```rust
impl<'a> Sum<&'a Saturating<u16>> for Saturating<u16>
```

Stable since 1.91.0.

The short-circuiting behavior of this implementation is unspecified. If you care about short-circuiting, use [`Iterator::fold`](../../iter/iterator-trait/folding/fold-and-note-to-implementors.md) directly.

## `Sum` for `Saturating<u32>`

```rust
impl Sum for Saturating<u32>
```

Stable since 1.91.0.

The short-circuiting behavior of this implementation is unspecified. If you care about short-circuiting, use [`Iterator::fold`](../../iter/iterator-trait/folding/fold-and-note-to-implementors.md) directly.

## `Sum<&'a Saturating<u32>>` for `Saturating<u32>`

```rust
impl<'a> Sum<&'a Saturating<u32>> for Saturating<u32>
```

Stable since 1.91.0.

The short-circuiting behavior of this implementation is unspecified. If you care about short-circuiting, use [`Iterator::fold`](../../iter/iterator-trait/folding/fold-and-note-to-implementors.md) directly.

Source: [`accum.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/iter/traits/accum.rs#L207).
