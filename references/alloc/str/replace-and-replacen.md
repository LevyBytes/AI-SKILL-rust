# `str`: replacing text with `replace` and `replacen`

## `replace`

```rust
pub fn replace<P>(&self, from: P, to: &str) -> String
where
    P: Pattern
```

`impl str`. Stable since 1.0.0.

Replaces all matches of a pattern with another string.

`replace` creates a new [`String`](../string/string-struct/string-struct.md), and copies the data from this string slice into it.
While doing so, it attempts to find matches of a pattern. If it finds any, it
replaces them with the replacement string slice.

### Examples

```rust
let s = "this is old";

assert_eq!("this is new", s.replace("old", "new"));
assert_eq!("than an old", s.replace("is", "an"));
```

When the pattern doesn't match, it returns this string slice as [`String`](../string/string-struct/string-struct.md):

```rust
let s = "this is old";
assert_eq!(s, s.replace("cookie monster", "little lamb"));
```

## `replacen`

```rust
pub fn replacen<P>(&self, pat: P, to: &str, count: usize) -> String
where
    P: Pattern
```

`impl str`. Stable since 1.16.0.

Replaces first N matches of a pattern with another string.

`replacen` creates a new [`String`](../string/string-struct/string-struct.md), and copies the data from this string slice into it.
While doing so, it attempts to find matches of a pattern. If it finds any, it
replaces them with the replacement string slice at most `count` times.

### Examples

```rust
let s = "foo foo 123 foo";
assert_eq!("new new 123 foo", s.replacen("foo", "new", 2));
assert_eq!("faa fao 123 foo", s.replacen('o', "a", 3));
assert_eq!("foo foo new23 foo", s.replacen(char::is_numeric, "new", 1));
```

When the pattern doesn't match, it returns this string slice as [`String`](../string/string-struct/string-struct.md):

```rust
let s = "this is old";
assert_eq!(s, s.replacen("cookie monster", "little lamb", 10));
```

Source: [`str.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/alloc/src/str.rs#L311).
