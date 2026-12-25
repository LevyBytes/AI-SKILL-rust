# `std::string::Drain` struct

```rust
pub struct Drain<'a> { /* private fields */ }
```

`std::string::Drain`, also `alloc::string::Drain`. Stable since 1.6.0.

A draining iterator for `String`.

This struct is created by the [`drain`](string-struct/removing-text/drain.md) method on [`String`](string-struct/string-struct.md). See its
documentation for more.

## `as_str`

```rust
#[must_use]
pub fn as_str(&self) -> &str
```

`impl<'a> Drain<'a>`. Stable since 1.55.0.

Returns the remaining (sub)string of this iterator as a slice.

### Examples

```rust
let mut s = String::from("abc");
let mut drain = s.drain(..);
assert_eq!(drain.as_str(), "abc");
let _ = drain.next().unwrap();
assert_eq!(drain.as_str(), "bc");
```

## Trait implementations

```rust
impl Debug for Drain<'_>
impl Sync for Drain<'_>
impl Send for Drain<'_>
impl Drop for Drain<'_>
impl<'a> AsRef<str> for Drain<'a>
impl<'a> AsRef<[u8]> for Drain<'a>
impl Iterator for Drain<'_>
impl DoubleEndedIterator for Drain<'_>
impl FusedIterator for Drain<'_>
```

Source: [`string.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/alloc/src/string.rs#L3567).
