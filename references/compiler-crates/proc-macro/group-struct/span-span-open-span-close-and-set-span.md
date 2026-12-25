# `Group`: `span`, `span_open`, `span_close` and `set_span`

## `span`

```rust
pub fn span(&self) -> Span
```

`impl Group`. Stable since 1.29.0.

Returns the span for the delimiters of this token stream, spanning the
entire `Group`.

```text
pub fn span(&self) -> Span {
           ^^^^^^^
```

## `span_open`

```rust
pub fn span_open(&self) -> Span
```

`impl Group`. Stable since 1.55.0.

Returns the span pointing to the opening delimiter of this group.

```text
pub fn span_open(&self) -> Span {
                ^
```

## `span_close`

```rust
pub fn span_close(&self) -> Span
```

`impl Group`. Stable since 1.55.0.

Returns the span pointing to the closing delimiter of this group.

```text
pub fn span_close(&self) -> Span {
                       ^
```

## `set_span`

```rust
pub fn set_span(&mut self, span: Span)
```

`impl Group`. Stable since 1.29.0.

Configures the span for this `Group`'s delimiters, but not its internal
tokens.

This method will **not** set the span of all the internal tokens spanned
by this group, but rather it will only set the span of the delimiter
tokens at the level of the `Group`.

Source: [`proc_macro`](https://github.com/rust-lang/rust/blob/1.100.1/library/proc_macro/src/lib.rs#L983).
