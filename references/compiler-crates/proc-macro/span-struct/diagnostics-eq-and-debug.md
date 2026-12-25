# `Span`: reporting with `error`, `warning`, `note` and `help`, comparing with `eq` and `Debug` output

## `error`

```rust
pub fn error<T: Into<String>>(self, message: T) -> Diagnostic
```

`impl Span`. Nightly-only: `proc_macro_diagnostic`.

Creates a new `Diagnostic` with the given `message` at the span
`self`.

## `warning`

```rust
pub fn warning<T: Into<String>>(self, message: T) -> Diagnostic
```

`impl Span`. Nightly-only: `proc_macro_diagnostic`.

Creates a new `Diagnostic` with the given `message` at the span
`self`.

## `note`

```rust
pub fn note<T: Into<String>>(self, message: T) -> Diagnostic
```

`impl Span`. Nightly-only: `proc_macro_diagnostic`.

Creates a new `Diagnostic` with the given `message` at the span
`self`.

## `help`

```rust
pub fn help<T: Into<String>>(self, message: T) -> Diagnostic
```

`impl Span`. Nightly-only: `proc_macro_diagnostic`.

Creates a new `Diagnostic` with the given `message` at the span
`self`.

## `eq`

```rust
pub fn eq(&self, other: &Span) -> bool
```

`impl Span`. Nightly-only: `proc_macro_span`.

Compares two spans to see if they're equal.

## `Debug` for `Span`

```rust
impl Debug for Span
```

Stable since 1.29.0.

Prints a span in a form convenient for debugging.

Source: [`proc_macro`](https://github.com/rust-lang/rust/blob/1.100.1/library/proc_macro/src/lib.rs#L767).
