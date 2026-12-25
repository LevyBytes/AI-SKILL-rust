# `str`: `trim_matches`

```rust
#[must_use = "this returns the trimmed string as a new slice, without modifying the original"]
pub fn trim_matches<P: Pattern>(&self, pat: P) -> &str
where
    for<'a> P::Searcher<'a>: DoubleEndedSearcher<'a>,
```

`impl str`. Stable since 1.0.0.

Returns a string slice with all prefixes and suffixes that match a
pattern repeatedly removed.

The [pattern](../../../str/pattern/pattern-module.md) can be a [`char`](../../char-type/char-type.md), a slice of [`char`](../../char-type/char-type.md)s, or a function
or closure that determines if a character matches.

## Examples

Simple patterns:

```rust
assert_eq!("11foo1bar11".trim_matches('1'), "foo1bar");
assert_eq!("123foo1bar123".trim_matches(char::is_numeric), "foo1bar");

let x: &[_] = &['1', '2'];
assert_eq!("12foo1bar12".trim_matches(x), "foo1bar");
```

A more complex pattern, using a closure:

```rust
assert_eq!("1foo1barXX".trim_matches(|c| c == '1' || c == 'X'), "foo1bar");
```

Source: [`str`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/str/mod.rs#L2376).
