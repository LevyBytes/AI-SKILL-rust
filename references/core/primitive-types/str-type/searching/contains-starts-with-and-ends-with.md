# `str`: `contains`, `starts_with` and `ends_with`

## `contains`

```rust
pub fn contains<P: Pattern>(&self, pat: P) -> bool
```

`impl str`. Stable since 1.0.0.

Returns `true` if the given pattern matches a sub-slice of
this string slice.

Returns `false` if it does not.

The [pattern](../../../str/pattern/pattern-module.md) can be a `&str`, [`char`](../../char-type/char-type.md), a slice of [`char`](../../char-type/char-type.md)s, or a
function or closure that determines if a character matches.

### Examples

```rust
let bananas = "bananas";

assert!(bananas.contains("nana"));
assert!(!bananas.contains("apples"));
```

## `starts_with`

```rust
pub fn starts_with<P: Pattern>(&self, pat: P) -> bool
```

`impl str`. Stable since 1.0.0.

Returns `true` if the given pattern matches a prefix of this
string slice.

Returns `false` if it does not.

The [pattern](../../../str/pattern/pattern-module.md) can be a `&str`, in which case this function will return true if
the `&str` is a prefix of this string slice.

The [pattern](../../../str/pattern/pattern-module.md) can also be a [`char`](../../char-type/char-type.md), a slice of [`char`](../../char-type/char-type.md)s, or a
function or closure that determines if a character matches.
These will only be checked against the first character of this string slice.
Look at the second example below regarding behavior for slices of [`char`](../../char-type/char-type.md)s.

### Examples

```rust
let bananas = "bananas";

assert!(bananas.starts_with("bana"));
assert!(!bananas.starts_with("nana"));
```

```rust
let bananas = "bananas";

// Note that both of these assert successfully.
assert!(bananas.starts_with(&['b', 'a', 'n', 'a']));
assert!(bananas.starts_with(&['a', 'b', 'c', 'd']));
```

## `ends_with`

```rust
pub fn ends_with<P: Pattern>(&self, pat: P) -> bool
where
    for<'a> P::Searcher<'a>: ReverseSearcher<'a>,
```

`impl str`. Stable since 1.0.0.

Returns `true` if the given pattern matches a suffix of this
string slice.

Returns `false` if it does not.

The [pattern](../../../str/pattern/pattern-module.md) can be a `&str`, [`char`](../../char-type/char-type.md), a slice of [`char`](../../char-type/char-type.md)s, or a
function or closure that determines if a character matches.

### Examples

```rust
let bananas = "bananas";

assert!(bananas.ends_with("anas"));
assert!(!bananas.ends_with("nana"));
```

Source: [`str`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/str/mod.rs#L1381).
