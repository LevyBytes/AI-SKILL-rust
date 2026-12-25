# `slice`: `SliceIndex<[T]>` implementations

## `SliceIndex<[T]>` for `usize`

```rust
impl<T> SliceIndex<[T]> for usize
```

Stable since 1.15.0; const is nightly-only: `const_index`.

The methods `index` and `index_mut` panic if the index is out of bounds.

## `SliceIndex<[T]>` for `Range<usize>`

```rust
impl<T> SliceIndex<[T]> for Range<usize>
```

Stable since 1.15.0; const is nightly-only: `const_index`.

The methods `index` and `index_mut` panic if:

- the start of the range is greater than the end of the range or
- the end of the range is out of bounds.

## `SliceIndex<[T]>` for `RangeTo<usize>`

```rust
impl<T> SliceIndex<[T]> for RangeTo<usize>
```

Stable since 1.15.0; const is nightly-only: `const_index`.

The methods `index` and `index_mut` panic if the end of the range is out of bounds.

## `SliceIndex<[T]>` for `RangeFrom<usize>`

```rust
impl<T> SliceIndex<[T]> for RangeFrom<usize>
```

Stable since 1.15.0; const is nightly-only: `const_index`.

The methods `index` and `index_mut` panic if the start of the range is out of bounds.

## `SliceIndex<[T]>` for `RangeInclusive<usize>`

```rust
impl<T> SliceIndex<[T]> for RangeInclusive<usize>
```

Stable since 1.26.0; const is nightly-only: `const_index`.

The methods `index` and `index_mut` panic if:

- the start of the range is greater than the end of the range or
- the end of the range is out of bounds.

## `SliceIndex<[T]>` for `RangeToInclusive<usize>`

```rust
impl<T> SliceIndex<[T]> for RangeToInclusive<usize>
```

Stable since 1.26.0; const is nightly-only: `const_index`.

The methods `index` and `index_mut` panic if the end of the range is out of bounds.

## `SliceIndex<[T]>` for `RangeToInclusive<usize>`

```rust
impl<T> SliceIndex<[T]> for RangeToInclusive<usize>
```

Stable since 1.96.0; const is nightly-only: `const_index`.

The methods `index` and `index_mut` panic if the end of the range is out of bounds.

Source: [`index.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/slice/index.rs#L179).
