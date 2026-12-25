# `Diagnostic`: child messages with `error`, `warning`, `note`, `help` and their `span_` forms

## `span_error`

```rust
pub fn span_error<S, T>(self, spans: S, message: T) -> Diagnostic
where
    S: MultiSpan,
    T: Into<String>,
```

`impl Diagnostic`. Nightly-only: `proc_macro_diagnostic`.

Adds a new child diagnostics message to `self` with the [`Level::Error`](../level-enum.md) level, and the given `spans` and `message`.

## `error`

```rust
pub fn error<T: Into<String>>(self, message: T) -> Diagnostic
```

`impl Diagnostic`. Nightly-only: `proc_macro_diagnostic`.

Adds a new child diagnostic message to `self` with the [`Level::Error`](../level-enum.md) level, and the given `message`.

## `span_warning`

```rust
pub fn span_warning<S, T>(self, spans: S, message: T) -> Diagnostic
where
    S: MultiSpan,
    T: Into<String>,
```

`impl Diagnostic`. Nightly-only: `proc_macro_diagnostic`.

Adds a new child diagnostics message to `self` with the [`Level::Warning`](../level-enum.md) level, and the given `spans` and `message`.

## `warning`

```rust
pub fn warning<T: Into<String>>(self, message: T) -> Diagnostic
```

`impl Diagnostic`. Nightly-only: `proc_macro_diagnostic`.

Adds a new child diagnostic message to `self` with the [`Level::Warning`](../level-enum.md) level, and the given `message`.

## `span_note`

```rust
pub fn span_note<S, T>(self, spans: S, message: T) -> Diagnostic
where
    S: MultiSpan,
    T: Into<String>,
```

`impl Diagnostic`. Nightly-only: `proc_macro_diagnostic`.

Adds a new child diagnostics message to `self` with the [`Level::Note`](../level-enum.md) level, and the given `spans` and `message`.

## `note`

```rust
pub fn note<T: Into<String>>(self, message: T) -> Diagnostic
```

`impl Diagnostic`. Nightly-only: `proc_macro_diagnostic`.

Adds a new child diagnostic message to `self` with the [`Level::Note`](../level-enum.md) level, and the given `message`.

## `span_help`

```rust
pub fn span_help<S, T>(self, spans: S, message: T) -> Diagnostic
where
    S: MultiSpan,
    T: Into<String>,
```

`impl Diagnostic`. Nightly-only: `proc_macro_diagnostic`.

Adds a new child diagnostics message to `self` with the [`Level::Help`](../level-enum.md) level, and the given `spans` and `message`.

## `help`

```rust
pub fn help<T: Into<String>>(self, message: T) -> Diagnostic
```

`impl Diagnostic`. Nightly-only: `proc_macro_diagnostic`.

Adds a new child diagnostic message to `self` with the [`Level::Help`](../level-enum.md) level, and the given `message`.

Source: [`diagnostic.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/proc_macro/src/diagnostic.rs#L114).
