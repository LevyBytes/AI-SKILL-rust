# `String`: the whole text as a slice with `as_str` and `as_mut_str`

## `as_str`

```rust
#[must_use]
pub const fn as_str(&self) -> &str
```

`impl String`. Stable since 1.7.0; const since 1.87.0.

Extracts a string slice containing the entire `String`.

### Examples

```rust
let s = String::from("foo");

assert_eq!("foo", s.as_str());
```

## `as_mut_str`

```rust
#[must_use]
pub const fn as_mut_str(&mut self) -> &mut str
```

`impl String`. Stable since 1.7.0; const since 1.87.0.

Converts a `String` into a mutable string slice.

### Examples

```rust
let mut s = String::from("foobar");
let s_mut_str = s.as_mut_str();

s_mut_str.make_ascii_uppercase();

assert_eq!("FOOBAR", s_mut_str);
```

Source: [`string.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/alloc/src/string.rs#L1077).
