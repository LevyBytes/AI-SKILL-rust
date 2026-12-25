# `std::str::pattern::Utf8Pattern` enum

```rust
pub enum Utf8Pattern<'a> {
    StringPattern(&'a str),
    CharPattern(char),
}
```

`std::str::pattern::Utf8Pattern`, also `core::str::pattern::Utf8Pattern`. Nightly-only: `pattern`.

Result of calling [`Pattern::as_utf8_pattern()`](pattern-searching-containment-and-stripping.md#as_utf8_pattern).
Can be used for inspecting the contents of a [`Pattern`](pattern-trait.md) in cases
where the underlying representation can be represented as UTF-8.

## Variants

- **`StringPattern`**: Type returned by String and str types.
  This stores `str` rather than bytes so callers cannot describe
  non-UTF-8 string patterns through this API.
- **`CharPattern`**: Type returned by char types.

## Trait implementations

```rust
impl<'a> Copy for Utf8Pattern<'a>
impl<'a> Clone for Utf8Pattern<'a>
impl<'a> Eq for Utf8Pattern<'a>
impl<'a> StructuralPartialEq for Utf8Pattern<'a>
impl<'a> PartialEq for Utf8Pattern<'a>
impl<'a> Debug for Utf8Pattern<'a>
```

Source: [`pattern.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/str/pattern.rs#L173).
