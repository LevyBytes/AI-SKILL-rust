# `std::str::pattern` module

Module `std::str::pattern`, also `core::str::pattern`. Nightly-only: `pattern`.

The string Pattern API.

The Pattern API provides a generic mechanism for using different pattern
types when searching through a string.

For more details, see the traits [`Pattern`](pattern-trait.md), [`Searcher`](searcher-trait.md),
[`ReverseSearcher`](reverse-searcher-trait.md), and [`DoubleEndedSearcher`](double-ended-searcher-trait.md).

Although this API is unstable, it is exposed via stable APIs on the
[`str`](../../primitive-types/str-type/str-type.md) type.

## Examples

[`Pattern`](pattern-trait.md) is [implemented](pattern-trait.md) in the stable API for
[`&str`](../../primitive-types/str-type/str-type.md), [`char`](../../primitive-types/char-type/char-type.md), slices of [`char`](../../primitive-types/char-type/char-type.md), and functions and closures
implementing `FnMut(char) -> bool`.

```rust
let s = "Can you find a needle in a haystack?";

// &str pattern
assert_eq!(s.find("you"), Some(4));
// char pattern
assert_eq!(s.find('n'), Some(2));
// array of chars pattern
assert_eq!(s.find(&['a', 'e', 'i', 'o', 'u']), Some(1));
// slice of chars pattern
assert_eq!(s.find(&['a', 'e', 'i', 'o', 'u'][..]), Some(1));
// closure pattern
assert_eq!(s.find(|c: char| c.is_ascii_punctuation()), Some(35));
```

Source: [`pattern.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/str/pattern.rs).
