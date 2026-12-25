# `str`: `strip_prefix`, `strip_suffix` and `strip_circumfix`

## `strip_prefix`

```rust
#[must_use = "this returns the remaining substring as a new slice, without modifying the original"]
pub fn strip_prefix<P: Pattern>(&self, prefix: P) -> Option<&str>
```

`impl str`. Stable since 1.45.0.

Returns a string slice with the prefix removed.

If the string starts with the pattern `prefix`, returns the substring after the prefix,
wrapped in `Some`. Unlike [`trim_start_matches`](trim-start-matches-and-trim-end-matches.md#trim_start_matches), this method removes the prefix exactly once.

If the string does not start with `prefix`, returns `None`.

The [pattern](../../../str/pattern/pattern-module.md) can be a `&str`, [`char`](../../char-type/char-type.md), a slice of [`char`](../../char-type/char-type.md)s, or a
function or closure that determines if a character matches.

### Examples

```rust
assert_eq!("foo:bar".strip_prefix("foo:"), Some("bar"));
assert_eq!("foo:bar".strip_prefix("bar"), None);
assert_eq!("foofoo".strip_prefix("foo"), Some("foo"));
```

## `strip_suffix`

```rust
#[must_use = "this returns the remaining substring as a new slice, without modifying the original"]
pub fn strip_suffix<P: Pattern>(&self, suffix: P) -> Option<&str>
where
    for<'a> P::Searcher<'a>: ReverseSearcher<'a>,
```

`impl str`. Stable since 1.45.0.

Returns a string slice with the suffix removed.

If the string ends with the pattern `suffix`, returns the substring before the suffix,
wrapped in `Some`.  Unlike [`trim_end_matches`](trim-start-matches-and-trim-end-matches.md#trim_end_matches), this method removes the suffix exactly once.

If the string does not end with `suffix`, returns `None`.

The [pattern](../../../str/pattern/pattern-module.md) can be a `&str`, [`char`](../../char-type/char-type.md), a slice of [`char`](../../char-type/char-type.md)s, or a
function or closure that determines if a character matches.

### Examples

```rust
assert_eq!("bar:foo".strip_suffix(":foo"), Some("bar"));
assert_eq!("bar:foo".strip_suffix("bar"), None);
assert_eq!("foofoo".strip_suffix("foo"), Some("foo"));
```

## `strip_circumfix`

```rust
#[must_use = "this returns the remaining substring as a new slice, without modifying the original"]
pub fn strip_circumfix<P: Pattern, S: Pattern>(
    &self,
    prefix: P,
    suffix: S,
) -> Option<&str>
where
    for<'a> S::Searcher<'a>: ReverseSearcher<'a>,
```

`impl str`. Stable since 1.98.0.

Returns a string slice with the prefix and suffix removed.

If the string starts with the pattern `prefix` and ends with
the pattern `suffix`, and the prefix and suffix don't overlap, returns
the substring after the prefix and before the suffix, wrapped in `Some`.
Unlike [`trim_start_matches`](trim-start-matches-and-trim-end-matches.md#trim_start_matches) and [`trim_end_matches`](trim-start-matches-and-trim-end-matches.md#trim_end_matches), this method removes both the prefix
and suffix exactly once.

If the string does not start with `prefix`, does not end with `suffix`,
or the prefix and suffix overlap in the string, returns `None`.

Each [pattern](../../../str/pattern/pattern-module.md) can be a `&str`, [`char`](../../char-type/char-type.md), a slice of [`char`](../../char-type/char-type.md)s, or a
function or closure that determines if a character matches.

### Examples

```rust
assert_eq!("bar:hello:foo".strip_circumfix("bar:", ":foo"), Some("hello"));
assert_eq!("bar:foo".strip_circumfix("foo", "foo"), None);
assert_eq!("foo:bar;".strip_circumfix("foo:", ';'), Some("bar"));
assert_eq!("foo:bar:baz".strip_circumfix("foo:bar:", ":bar:baz"), None);
```

Source: [`str`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/str/mod.rs#L2457).
