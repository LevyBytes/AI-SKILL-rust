# `str`: `Pattern` for `&str`

```rust
impl<'b> Pattern for &'b str {
    fn is_prefix_of(self, haystack: &str) -> bool;
    fn is_contained_in(self, haystack: &str) -> bool;
    fn strip_prefix_of(self, haystack: &str) -> Option<&str>;
    fn is_suffix_of<'a>(self, haystack: &'a str) -> bool
    where
        Self::Searcher<'a>: ReverseSearcher<'a>,;
    fn strip_suffix_of<'a>(self, haystack: &'a str) -> Option<&'a str>
    where
        Self::Searcher<'a>: ReverseSearcher<'a>,;
}
```

Nightly-only: `pattern`.

Non-allocating substring search.

Will handle the pattern `""` as returning empty matches at each character
boundary.

## Examples

```rust
assert_eq!("Hello world".find("world"), Some(6));
```

## `is_prefix_of`

Checks whether the pattern matches at the front of the haystack.

## `is_contained_in`

Checks whether the pattern matches anywhere in the haystack

## `strip_prefix_of`

Removes the pattern from the front of haystack, if it matches.

## `is_suffix_of`

Checks whether the pattern matches at the back of the haystack.

## `strip_suffix_of`

Removes the pattern from the back of haystack, if it matches.

Source: [`pattern.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/str/pattern.rs#L973).
