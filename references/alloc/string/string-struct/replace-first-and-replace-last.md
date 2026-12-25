# `String`: replacing one match in place with `replace_first` and `replace_last`

## `replace_first`

```rust
pub fn replace_first<P: Pattern>(&mut self, from: P, to: &str)
```

`impl String`. Nightly-only: `string_replace_in_place`.

Replaces the leftmost occurrence of a pattern with another string, in-place.

This method can be preferred over [`string = string.replacen(..., 1);`](../../str/replace-and-replacen.md#replacen),
as it can use the `String`'s existing capacity to prevent a reallocation if
sufficient space is available.

### Examples

Basic usage:

```rust
#![feature(string_replace_in_place)]

let mut s = String::from("Test Results: ❌❌❌");

// Replace the leftmost ❌ with a ✅
s.replace_first('❌', "✅");
assert_eq!(s, "Test Results: ✅❌❌");
```

## `replace_last`

```rust
pub fn replace_last<P: Pattern>(&mut self, from: P, to: &str)
where
    for<'a> P::Searcher<'a>: ReverseSearcher<'a>,
```

`impl String`. Nightly-only: `string_replace_in_place`.

Replaces the rightmost occurrence of a pattern with another string, in-place.

### Examples

Basic usage:

```rust
#![feature(string_replace_in_place)]

let mut s = String::from("Test Results: ❌❌❌");

// Replace the rightmost ❌ with a ✅
s.replace_last('❌', "✅");
assert_eq!(s, "Test Results: ❌❌✅");
```

Source: [`string.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/alloc/src/string.rs#L2172).
