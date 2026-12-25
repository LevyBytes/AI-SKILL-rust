# `Option`: `as_slice` and `as_mut_slice`

## `as_slice`

```rust
#[must_use]
pub const fn as_slice(&self) -> &[T]
```

`impl<T> Option<T>`. Stable since 1.75.0; const since 1.84.0.

Returns a slice of the contained value, if any. If this is `None`, an
empty slice is returned. This can be useful to have a single type of
iterator over an `Option` or slice.

Note: Should you have an `Option<&T>` and wish to get a slice of `T`,
you can unpack it via `opt.map_or(&[], std::slice::from_ref)`.

### Examples

```rust
assert_eq!(
    [Some(1234).as_slice(), None.as_slice()],
    [&[1234][..], &[][..]],
);
```

The inverse of this function is (discounting
borrowing) [`[_]::first`](../../primitive-types/slice-type/element-access/first-first-mut-last-and-last-mut.md#first):

```rust
for i in [Some(1234_u16), None] {
    assert_eq!(i.as_ref(), i.as_slice().first());
}
```

## `as_mut_slice`

```rust
#[must_use]
pub const fn as_mut_slice(&mut self) -> &mut [T]
```

`impl<T> Option<T>`. Stable since 1.75.0; const since 1.84.0.

Returns a mutable slice of the contained value, if any. If this is
`None`, an empty slice is returned. This can be useful to have a
single type of iterator over an `Option` or slice.

Note: Should you have an `Option<&mut T>` instead of a
`&mut Option<T>`, which this method takes, you can obtain a mutable
slice via `opt.map_or(&mut [], std::slice::from_mut)`.

### Examples

```rust
assert_eq!(
    [Some(1234).as_mut_slice(), None.as_mut_slice()],
    [&mut [1234][..], &mut [][..]],
);
```

The result is a mutable slice of zero or one items that points into
our original `Option`:

```rust
let mut x = Some(1234);
x.as_mut_slice()[0] += 1;
assert_eq!(x, Some(1235));
```

The inverse of this method (discounting borrowing)
is [`[_]::first_mut`](../../primitive-types/slice-type/element-access/first-first-mut-last-and-last-mut.md#first_mut):

```rust
assert_eq!(Some(123).as_mut_slice().first_mut(), Some(&mut 123))
```

Source: [`option.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/option.rs#L844).
