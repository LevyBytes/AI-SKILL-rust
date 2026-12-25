# `Diagnostic`: `new`, `spanned` and `emit`

## `new`

```rust
pub fn new<T: Into<String>>(level: Level, message: T) -> Diagnostic
```

`impl Diagnostic`. Nightly-only: `proc_macro_diagnostic`.

Creates a new diagnostic with the given `level` and `message`.

## `spanned`

```rust
pub fn spanned<S, T>(spans: S, level: Level, message: T) -> Diagnostic
where
    S: MultiSpan,
    T: Into<String>,
```

`impl Diagnostic`. Nightly-only: `proc_macro_diagnostic`.

Creates a new diagnostic with the given `level` and `message` pointing to
the given set of `spans`.

## `emit`

```rust
pub fn emit(self)
```

`impl Diagnostic`. Nightly-only: `proc_macro_diagnostic`.

Emit the diagnostic.

Source: [`diagnostic.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/proc_macro/src/diagnostic.rs#L99).
