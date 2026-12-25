# `TokenTree`: `span` and `set_span`

## `span`

```rust
pub fn span(&self) -> Span
```

`impl TokenTree`. Stable since 1.29.0.

Returns the span of this tree, delegating to the `span` method of
the contained token or a delimited stream.

## `set_span`

```rust
pub fn set_span(&mut self, span: Span)
```

`impl TokenTree`. Stable since 1.29.0.

Configures the span for *only this token*.

Note that if this token is a `Group` then this method will not configure
the span of each of the internal tokens, this will simply delegate to
the `set_span` method of each variant.

Source: [`proc_macro`](https://github.com/rust-lang/rust/blob/1.100.1/library/proc_macro/src/lib.rs#L808).
