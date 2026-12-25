# `slice`: `trim_prefix` and `trim_suffix`

## `trim_prefix`

```rust
#[must_use = "returns the subslice without modifying the original"]
pub fn trim_prefix<P: SlicePattern<Item = T> + ?Sized>(&self, prefix: &P) -> &[T]
where
    T: PartialEq,
```

`impl<T> [T]`. Stable since 1.100.0.

Returns a subslice with the optional prefix removed.

If the slice starts with `prefix`, returns the subslice after the prefix.  If `prefix`
is empty or the slice does not start with `prefix`, simply returns the original slice.
If `prefix` is equal to the original slice, returns an empty slice.

### Examples

```rust
let v = &[10, 40, 30];

// Prefix present - removes it
assert_eq!(v.trim_prefix(&[10]), &[40, 30][..]);
assert_eq!(v.trim_prefix(&[10, 40]), &[30][..]);
assert_eq!(v.trim_prefix(&[10, 40, 30]), &[][..]);

// Prefix absent - returns original slice
assert_eq!(v.trim_prefix(&[50]), &[10, 40, 30][..]);
assert_eq!(v.trim_prefix(&[10, 50]), &[10, 40, 30][..]);

let prefix : &str = "he";
assert_eq!(b"hello".trim_prefix(prefix.as_bytes()), b"llo".as_ref());
```

## `trim_suffix`

```rust
#[must_use = "returns the subslice without modifying the original"]
pub fn trim_suffix<P: SlicePattern<Item = T> + ?Sized>(&self, suffix: &P) -> &[T]
where
    T: PartialEq,
```

`impl<T> [T]`. Stable since 1.100.0.

Returns a subslice with the optional suffix removed.

If the slice ends with `suffix`, returns the subslice before the suffix.  If `suffix`
is empty or the slice does not end with `suffix`, simply returns the original slice.
If `suffix` is equal to the original slice, returns an empty slice.

### Examples

```rust
let v = &[10, 40, 30];

// Suffix present - removes it
assert_eq!(v.trim_suffix(&[30]), &[10, 40][..]);
assert_eq!(v.trim_suffix(&[40, 30]), &[10][..]);
assert_eq!(v.trim_suffix(&[10, 40, 30]), &[][..]);

// Suffix absent - returns original slice
assert_eq!(v.trim_suffix(&[50]), &[10, 40, 30][..]);
assert_eq!(v.trim_suffix(&[50, 30]), &[10, 40, 30][..]);
```

Source: [`slice`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/slice/mod.rs#L2805).
