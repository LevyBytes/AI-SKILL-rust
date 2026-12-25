# `Literal`: `span`, `set_span` and `subspan`

## `span`

```rust
pub fn span(&self) -> Span
```

`impl Literal`. Stable since 1.29.0.

Returns the span encompassing this literal.

## `set_span`

```rust
pub fn set_span(&mut self, span: Span)
```

`impl Literal`. Stable since 1.29.0.

Configures the span associated for this literal.

## `subspan`

```rust
pub fn subspan<R: RangeBounds<usize>>(&self, range: R) -> Option<Span>
```

`impl Literal`. Nightly-only: `proc_macro_span`.

Returns a `Span` that is a subset of `self.span()` containing only the
source bytes in range `range`. Returns `None` if the would-be trimmed
span is outside the bounds of `self`.

Source: [`proc_macro`](https://github.com/rust-lang/rust/blob/1.100.1/library/proc_macro/src/lib.rs#L1563).
