# `slice`: `strip_circumfix`

```rust
#[must_use = "returns the subslice without modifying the original"]
pub fn strip_circumfix<S, P>(&self, prefix: &P, suffix: &S) -> Option<&[T]>
where
    T: PartialEq,
    S: SlicePattern<Item = T> + ?Sized,
    P: SlicePattern<Item = T> + ?Sized,
```

`impl<T> [T]`. Stable since 1.98.0.

Returns a subslice with the prefix and suffix removed.

If the slice starts with `prefix`, ends with `suffix`, and
the prefix and suffix don't overlap, returns the subslice after
the prefix and before the suffix, wrapped in `Some`.

If the slice does not start with `prefix`, does not end with `suffix`,
or the prefix and suffix overlap in the slice, returns `None`.

## Examples

```rust
let v = &[10, 50, 40, 30];
assert_eq!(v.strip_circumfix(&[10], &[30]), Some(&[50, 40][..]));
assert_eq!(v.strip_circumfix(&[10], &[40, 30]), Some(&[50][..]));
assert_eq!(v.strip_circumfix(&[10, 50], &[40, 30]), Some(&[][..]));
assert_eq!(v.strip_circumfix(&[50], &[30]), None);
assert_eq!(v.strip_circumfix(&[10], &[40]), None);
assert_eq!(v.strip_circumfix(&[], &[40, 30]), Some(&[10, 50][..]));
assert_eq!(v.strip_circumfix(&[10, 50], &[]), Some(&[40, 30][..]));
assert_eq!(v.strip_circumfix(&[10, 50, 40], &[50, 40, 30]), None);
```

Source: [`slice`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/slice/mod.rs#L2771).
