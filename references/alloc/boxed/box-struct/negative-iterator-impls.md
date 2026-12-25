# `Box`: why `Box<[T]>` and `Box<[I; N]>` never implement `Iterator`

## `Iterator` for `Box<[T], A>`

```rust
impl<T, A: Allocator> !Iterator for Box<[T], A>
```

Stable since 1.80.0.

This implementation is required to make sure that the `Box<[T]>: IntoIterator`
implementation doesn't overlap with `IntoIterator for T where T: Iterator` blanket.

## `Iterator` for `&'a Box<[T], A>`

```rust
impl<'a, T, A: Allocator> !Iterator for &'a Box<[T], A>
```

Stable since 1.80.0.

This implementation is required to make sure that the `&Box<[T]>: IntoIterator`
implementation doesn't overlap with `IntoIterator for T where T: Iterator` blanket.

## `Iterator` for `&'a mut Box<[T], A>`

```rust
impl<'a, T, A: Allocator> !Iterator for &'a mut Box<[T], A>
```

Stable since 1.80.0.

This implementation is required to make sure that the `&mut Box<[T]>: IntoIterator`
implementation doesn't overlap with `IntoIterator for T where T: Iterator` blanket.

## `Iterator` for `Box<[I; N], A>`

```rust
impl<I, const N: usize, A: Allocator> !Iterator for Box<[I; N], A>
```

Stable since 1.99.0.

This implementation is required to make sure that the `Box<[I; N]>: IntoIterator`
implementation doesn't overlap with `IntoIterator for T where T: Iterator` blanket.

## `Iterator` for `&'a Box<[I; N], A>`

```rust
impl<'a, const N: usize, I, A: Allocator> !Iterator for &'a Box<[I; N], A>
```

Stable since 1.99.0.

This implementation is required to make sure that the `&Box<[I; N]>: IntoIterator`
implementation doesn't overlap with `IntoIterator for T where T: Iterator` blanket.

## `Iterator` for `&'a mut Box<[I; N], A>`

```rust
impl<'a, const N: usize, I, A: Allocator> !Iterator for &'a mut Box<[I; N], A>
```

Stable since 1.99.0.

This implementation is required to make sure that the `&mut Box<[I; N]>: IntoIterator`
implementation doesn't overlap with `IntoIterator for T where T: Iterator` blanket.

Source: [`iter.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/alloc/src/boxed/iter.rs#L99).
