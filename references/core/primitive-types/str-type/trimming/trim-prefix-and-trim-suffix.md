# `str`: `trim_prefix` and `trim_suffix`

## `trim_prefix`

```rust
#[must_use = "this returns the remaining substring as a new slice, without modifying the original"]
pub fn trim_prefix<P: Pattern>(&self, prefix: P) -> &str
```

`impl str`. Stable since 1.100.0.

Returns a string slice with the optional prefix removed.

If the string starts with the pattern `prefix`, returns the substring after the prefix.
Unlike [`strip_prefix`](strip-prefix-strip-suffix-and-strip-circumfix.md#strip_prefix), this method always returns `&str` for easy method chaining,
instead of returning [`Option<&str>`](../../../option/option-enum/option-enum.md).

If the string does not start with `prefix`, returns the original string unchanged.

The [pattern](../../../str/pattern/pattern-module.md) can be a `&str`, [`char`](../../char-type/char-type.md), a slice of [`char`](../../char-type/char-type.md)s, or a
function or closure that determines if a character matches.

### Examples

```rust
// Prefix present - removes it
assert_eq!("foo:bar".trim_prefix("foo:"), "bar");
assert_eq!("foofoo".trim_prefix("foo"), "foo");

// Prefix absent - returns original string
assert_eq!("foo:bar".trim_prefix("bar"), "foo:bar");

// Method chaining example
assert_eq!("<https://example.com/>".trim_prefix('<').trim_suffix('>'), "https://example.com/");
```

## `trim_suffix`

```rust
#[must_use = "this returns the remaining substring as a new slice, without modifying the original"]
pub fn trim_suffix<P: Pattern>(&self, suffix: P) -> &str
where
    for<'a> P::Searcher<'a>: ReverseSearcher<'a>,
```

`impl str`. Stable since 1.100.0.

Returns a string slice with the optional suffix removed.

If the string ends with the pattern `suffix`, returns the substring before the suffix.
Unlike [`strip_suffix`](strip-prefix-strip-suffix-and-strip-circumfix.md#strip_suffix), this method always returns `&str` for easy method chaining,
instead of returning [`Option<&str>`](../../../option/option-enum/option-enum.md).

If the string does not end with `suffix`, returns the original string unchanged.

The [pattern](../../../str/pattern/pattern-module.md) can be a `&str`, [`char`](../../char-type/char-type.md), a slice of [`char`](../../char-type/char-type.md)s, or a
function or closure that determines if a character matches.

### Examples

```rust
// Suffix present - removes it
assert_eq!("bar:foo".trim_suffix(":foo"), "bar");
assert_eq!("foofoo".trim_suffix("foo"), "foo");

// Suffix absent - returns original string
assert_eq!("bar:foo".trim_suffix("bar"), "bar:foo");

// Method chaining example
assert_eq!("<https://example.com/>".trim_prefix('<').trim_suffix('>'), "https://example.com/");
```

Source: [`str`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/str/mod.rs#L2560).
