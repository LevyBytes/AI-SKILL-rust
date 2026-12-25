# `String`: `as_mut_vec`

```rust
pub const unsafe fn as_mut_vec(&mut self) -> &mut Vec<u8>
```

`impl String`. Stable since 1.0.0; const since 1.87.0.

Returns a mutable reference to the contents of this `String`.

## Safety

This function is unsafe because the returned `&mut Vec` allows writing
bytes which are not valid UTF-8. If this constraint is violated, using
the original `String` after dropping the `&mut Vec` may violate memory
safety, as the rest of the standard library assumes that `String`s are
valid UTF-8.

## Examples

```rust
let mut s = String::from("hello");

unsafe {
    let vec = s.as_mut_vec();
    assert_eq!(&[104, 101, 108, 108, 111][..], &vec[..]);

    vec.reverse();
}
assert_eq!(s, "olleh");
```

Source: [`string.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/alloc/src/string.rs#L1882).
