# `slice`: `contains`

```rust
#[must_use]
pub fn contains(&self, x: &T) -> bool
where
    T: PartialEq,
```

`impl<T> [T]`. Stable since 1.0.0.

Returns `true` if the slice contains an element with the given value.

This operation is *O*(*n*).

Note that if you have a sorted slice, [`binary_search`](binary-search.md) may be faster.

## Examples

```rust
let v = [10, 40, 30];
assert!(v.contains(&30));
assert!(!v.contains(&50));
```

If you do not have a `&T`, but some other value that you can compare
with one (for example, `String` implements `PartialEq<str>`), you can
use `iter().any`:

```rust
let v = [String::from("hello"), String::from("world")]; // slice of `String`
assert!(v.iter().any(|e| e == "hello")); // search with `&str`
assert!(!v.iter().any(|e| e == "hi"));
```

Source: [`slice`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/slice/mod.rs#L2602).
