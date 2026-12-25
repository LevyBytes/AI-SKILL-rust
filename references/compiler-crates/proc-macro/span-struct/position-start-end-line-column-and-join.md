# `Span`: position with `start`, `end`, `line`, `column`, `byte_range` and `join`

## `start`

```rust
pub fn start(&self) -> Span
```

`impl Span`. Stable since 1.88.0.

Creates an empty span pointing to directly before this span.

## `end`

```rust
pub fn end(&self) -> Span
```

`impl Span`. Stable since 1.88.0.

Creates an empty span pointing to directly after this span.

## `join`

```rust
pub fn join(&self, other: Span) -> Option<Span>
```

`impl Span`. Nightly-only: `proc_macro_span`.

Creates a new span encompassing `self` and `other`.

Returns `None` if `self` and `other` are from different files.

## `byte_range`

```rust
pub fn byte_range(&self) -> Range<usize>
```

`impl Span`. Nightly-only: `proc_macro_span`.

Returns the span's byte position range in the source file.

## `line`

```rust
pub fn line(&self) -> usize
```

`impl Span`. Stable since 1.88.0.

The one-indexed line of the source file where the span starts.

To obtain the line of the span's end, use `span.end().line()`.

## `column`

```rust
pub fn column(&self) -> usize
```

`impl Span`. Stable since 1.88.0.

The one-indexed column of the source file where the span starts.

To obtain the column of the span's end, use `span.end().column()`.

Source: [`proc_macro`](https://github.com/rust-lang/rust/blob/1.100.1/library/proc_macro/src/lib.rs#L668).
