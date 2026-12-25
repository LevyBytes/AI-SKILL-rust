# `str`: `split_once` and `rsplit_once`

## `split_once`

```rust
pub fn split_once<P: Pattern>(&self, delimiter: P) -> Option<(&str, &str)>
```

`impl str`. Stable since 1.52.0.

Splits the string on the first occurrence of the specified delimiter and
returns prefix before delimiter and suffix after delimiter.

### Examples

```rust
assert_eq!("cfg".split_once('='), None);
assert_eq!("cfg=".split_once('='), Some(("cfg", "")));
assert_eq!("cfg=foo".split_once('='), Some(("cfg", "foo")));
assert_eq!("cfg=foo=bar".split_once('='), Some(("cfg", "foo=bar")));
```

## `rsplit_once`

```rust
pub fn rsplit_once<P: Pattern>(&self, delimiter: P) -> Option<(&str, &str)>
where
    for<'a> P::Searcher<'a>: ReverseSearcher<'a>,
```

`impl str`. Stable since 1.52.0.

Splits the string on the last occurrence of the specified delimiter and
returns prefix before delimiter and suffix after delimiter.

### Examples

```rust
assert_eq!("cfg".rsplit_once('='), None);
assert_eq!("cfg=".rsplit_once('='), Some(("cfg", "")));
assert_eq!("cfg=foo".rsplit_once('='), Some(("cfg", "foo")));
assert_eq!("cfg=foo=bar".rsplit_once('='), Some(("cfg=foo", "bar")));
```

Source: [`str`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/str/mod.rs#L1984).
