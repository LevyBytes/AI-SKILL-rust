# `str`: deprecated `trim_left_matches` and `trim_right_matches`

## `trim_left_matches`

```rust
pub fn trim_left_matches<P: Pattern>(&self, pat: P) -> &str
```

`impl str`. Stable since 1.0.0. Deprecated since 1.33.0: superseded by `trim_start_matches`.

Returns a string slice with all prefixes that match a pattern
repeatedly removed.

The [pattern](../../../str/pattern/pattern-module.md) can be a `&str`, [`char`](../../char-type/char-type.md), a slice of [`char`](../../char-type/char-type.md)s, or a
function or closure that determines if a character matches.

### Text directionality

A string is a sequence of bytes. 'Left' in this context means the first
position of that byte string; for a language like Arabic or Hebrew
which are 'right to left' rather than 'left to right', this will be
the _right_ side, not the left.

### Examples

```rust
assert_eq!("11foo1bar11".trim_left_matches('1'), "foo1bar11");
assert_eq!("123foo1bar123".trim_left_matches(char::is_numeric), "foo1bar123");

let x: &[_] = &['1', '2'];
assert_eq!("12foo1bar12".trim_left_matches(x), "foo1bar12");
```

## `trim_right_matches`

```rust
pub fn trim_right_matches<P: Pattern>(&self, pat: P) -> &str
where
    for<'a> P::Searcher<'a>: ReverseSearcher<'a>,
```

`impl str`. Stable since 1.0.0. Deprecated since 1.33.0: superseded by `trim_end_matches`.

Returns a string slice with all suffixes that match a pattern
repeatedly removed.

The [pattern](../../../str/pattern/pattern-module.md) can be a `&str`, [`char`](../../char-type/char-type.md), a slice of [`char`](../../char-type/char-type.md)s, or a
function or closure that determines if a character matches.

### Text directionality

A string is a sequence of bytes. 'Right' in this context means the last
position of that byte string; for a language like Arabic or Hebrew
which are 'right to left' rather than 'left to right', this will be
the _left_ side, not the right.

### Examples

Simple patterns:

```rust
assert_eq!("11foo1bar11".trim_right_matches('1'), "11foo1bar");
assert_eq!("123foo1bar123".trim_right_matches(char::is_numeric), "123foo1bar");

let x: &[_] = &['1', '2'];
assert_eq!("12foo1bar12".trim_right_matches(x), "12foo1bar");
```

A more complex pattern, using a closure:

```rust
assert_eq!("1fooX".trim_right_matches(|c| c == '1' || c == 'X'), "1foo");
```

Source: [`str`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/str/mod.rs#L2682).
