# `str`: `get` and `get_mut`

## `get`

```rust
pub fn get<I: SliceIndex<str>>(&self, i: I) -> Option<&I::Output>
```

`impl str`. Stable since 1.20.0; const is nightly-only: `const_index`.

Returns a subslice of `str`.

This is the non-panicking alternative to indexing the `str`. Returns
[`None`](../../../option/option-enum/option-enum.md) whenever equivalent indexing operation would panic.

### Examples

```rust
let v = String::from("🗻∈🌏");

assert_eq!(Some("🗻"), v.get(0..4));

// indices not on UTF-8 sequence boundaries
assert!(v.get(1..).is_none());
assert!(v.get(..8).is_none());

// out of bounds
assert!(v.get(..42).is_none());
```

## `get_mut`

```rust
pub fn get_mut<I: SliceIndex<str>>(&mut self, i: I) -> Option<&mut I::Output>
```

`impl str`. Stable since 1.20.0; const is nightly-only: `const_index`.

Returns a mutable subslice of `str`.

This is the non-panicking alternative to indexing the `str`. Returns
[`None`](../../../option/option-enum/option-enum.md) whenever equivalent indexing operation would panic.

### Examples

```rust
let mut v = String::from("hello");
// correct length
assert!(v.get_mut(0..5).is_some());
// out of bounds
assert!(v.get_mut(..42).is_none());
assert_eq!(Some("he"), v.get_mut(0..2).map(|v| &*v));

assert_eq!("hello", v);
{
    let s = v.get_mut(0..2);
    let s = s.map(|s| {
        s.make_ascii_uppercase();
        &*s
    });
    assert_eq!(Some("HE"), s);
}
assert_eq!("HEllo", v);
```

Source: [`str`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/str/mod.rs#L634).
