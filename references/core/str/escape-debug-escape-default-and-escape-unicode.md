# `std::str::EscapeDebug`, `EscapeDefault` and `EscapeUnicode` structs

## `EscapeDebug` struct

```rust
pub struct EscapeDebug<'a> { /* private fields */ }
```

`std::str::EscapeDebug`, also `core::str::EscapeDebug`. Stable since 1.34.0.

The return type of [`str::escape_debug`](../primitive-types/str-type/escaping/escape-debug.md).

### Trait implementations

```rust
impl<'a> Clone for EscapeDebug<'a>
impl<'a> Debug for EscapeDebug<'a>
impl<'a> Display for EscapeDebug<'a>
impl<'a> Iterator for EscapeDebug<'a>
impl<'a> FusedIterator for EscapeDebug<'a>
```

## `EscapeDefault` struct

```rust
pub struct EscapeDefault<'a> { /* private fields */ }
```

`std::str::EscapeDefault`, also `core::str::EscapeDefault`. Stable since 1.34.0.

The return type of [`str::escape_default`](../primitive-types/str-type/escaping/escape-default.md).

### Trait implementations

```rust
impl<'a> Clone for EscapeDefault<'a>
impl<'a> Debug for EscapeDefault<'a>
impl<'a> Display for EscapeDefault<'a>
impl<'a> Iterator for EscapeDefault<'a>
impl<'a> FusedIterator for EscapeDefault<'a>
```

## `EscapeUnicode` struct

```rust
pub struct EscapeUnicode<'a> { /* private fields */ }
```

`std::str::EscapeUnicode`, also `core::str::EscapeUnicode`. Stable since 1.34.0.

The return type of [`str::escape_unicode`](../primitive-types/str-type/escaping/escape-unicode.md).

### Trait implementations

```rust
impl<'a> Clone for EscapeUnicode<'a>
impl<'a> Debug for EscapeUnicode<'a>
impl<'a> Display for EscapeUnicode<'a>
impl<'a> Iterator for EscapeUnicode<'a>
impl<'a> FusedIterator for EscapeUnicode<'a>
```

Source: [`iter.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/str/iter.rs#L1581).
