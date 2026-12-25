# `Pattern`: `into_searcher`, `is_contained_in`, `is_prefix_of`, `is_suffix_of`, `strip_prefix_of`, `strip_suffix_of` and `as_utf8_pattern`

## `Searcher`

```rust
type Searcher<'a>: Searcher<'a>
```

Required. Nightly-only: `pattern`.

Associated searcher for this pattern

## `into_searcher`

```rust
fn into_searcher(self, haystack: &str) -> Self::Searcher<'_>
```

Required. Nightly-only: `pattern`.

Constructs the associated searcher from
`self` and the `haystack` to search in.

## `is_contained_in`

```rust
fn is_contained_in(self, haystack: &str) -> bool
```

Provided. Nightly-only: `pattern`.

Checks whether the pattern matches anywhere in the haystack

## `is_prefix_of`

```rust
fn is_prefix_of(self, haystack: &str) -> bool
```

Provided. Nightly-only: `pattern`.

Checks whether the pattern matches at the front of the haystack

## `is_suffix_of`

```rust
fn is_suffix_of<'a>(self, haystack: &'a str) -> bool
where
    Self::Searcher<'a>: ReverseSearcher<'a>,
```

Provided. Nightly-only: `pattern`.

Checks whether the pattern matches at the back of the haystack

## `strip_prefix_of`

```rust
fn strip_prefix_of(self, haystack: &str) -> Option<&str>
```

Provided. Nightly-only: `pattern`.

Removes the pattern from the front of haystack, if it matches.

## `strip_suffix_of`

```rust
fn strip_suffix_of<'a>(self, haystack: &'a str) -> Option<&'a str>
where
    Self::Searcher<'a>: ReverseSearcher<'a>,
```

Provided. Nightly-only: `pattern`.

Removes the pattern from the back of haystack, if it matches.

## `as_utf8_pattern`

```rust
fn as_utf8_pattern(&self) -> Option<Utf8Pattern<'_>>
```

Provided. Nightly-only: `pattern`.

Returns the pattern as UTF-8 if possible.

Source: [`pattern.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/str/pattern.rs#L101).
