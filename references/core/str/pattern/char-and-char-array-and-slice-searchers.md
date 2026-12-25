# `std::str::pattern`: `CharSearcher`, `CharArraySearcher`, `CharArrayRefSearcher` and `CharSliceSearcher`

## `CharSearcher` struct

```rust
pub struct CharSearcher<'a> { /* private fields */ }
```

`std::str::pattern::CharSearcher`, also `core::str::pattern::CharSearcher`. Nightly-only: `pattern`.

Associated type for `<char as Pattern>::Searcher<'a>`.

### Trait implementations

```rust
impl<'a> Clone for CharSearcher<'a>
impl<'a> Debug for CharSearcher<'a>
impl<'a> Searcher<'a> for CharSearcher<'a>
impl<'a> ReverseSearcher<'a> for CharSearcher<'a>
impl<'a> DoubleEndedSearcher<'a> for CharSearcher<'a>
```

## `CharArraySearcher` struct

```rust
pub struct CharArraySearcher<'a, const N: usize>(/* private fields */);
```

`std::str::pattern::CharArraySearcher`, also `core::str::pattern::CharArraySearcher`. Nightly-only: `pattern`.

Associated type for `<[char; N] as Pattern>::Searcher<'a>`.

### Trait implementations

```rust
impl<'a, const N: usize> Clone for CharArraySearcher<'a, N>
impl<'a, const N: usize> Debug for CharArraySearcher<'a, N>
impl<'a, const N: usize> Searcher<'a> for CharArraySearcher<'a, N>
impl<'a, const N: usize> ReverseSearcher<'a> for CharArraySearcher<'a, N>
impl<'a, const N: usize> DoubleEndedSearcher<'a> for CharArraySearcher<'a, N>
```

## `CharArrayRefSearcher` struct

```rust
pub struct CharArrayRefSearcher<'a, 'b, const N: usize>(/* private fields */);
```

`std::str::pattern::CharArrayRefSearcher`, also `core::str::pattern::CharArrayRefSearcher`. Nightly-only: `pattern`.

Associated type for `<&[char; N] as Pattern>::Searcher<'a>`.

### Trait implementations

```rust
impl<'a, 'b, const N: usize> Clone for CharArrayRefSearcher<'a, 'b, N>
impl<'a, 'b, const N: usize> Debug for CharArrayRefSearcher<'a, 'b, N>
impl<'a, 'b, const N: usize> Searcher<'a> for CharArrayRefSearcher<'a, 'b, N>
impl<'a, 'b, const N: usize> ReverseSearcher<'a> for CharArrayRefSearcher<'a, 'b, N>
impl<'a, 'b, const N: usize> DoubleEndedSearcher<'a> for CharArrayRefSearcher<'a, 'b, N>
```

## `CharSliceSearcher` struct

```rust
pub struct CharSliceSearcher<'a, 'b>(/* private fields */);
```

`std::str::pattern::CharSliceSearcher`, also `core::str::pattern::CharSliceSearcher`. Nightly-only: `pattern`.

Associated type for `<&[char] as Pattern>::Searcher<'a>`.

### Trait implementations

```rust
impl<'a, 'b> Clone for CharSliceSearcher<'a, 'b>
impl<'a, 'b> Debug for CharSliceSearcher<'a, 'b>
impl<'a, 'b> Searcher<'a> for CharSliceSearcher<'a, 'b>
impl<'a, 'b> ReverseSearcher<'a> for CharSliceSearcher<'a, 'b>
impl<'a, 'b> DoubleEndedSearcher<'a> for CharSliceSearcher<'a, 'b>
```

Source: [`pattern.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/str/pattern.rs#L370).
