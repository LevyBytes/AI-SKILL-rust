# `Diagnostic`: reading and setting `level`, `message` and `spans`, and listing `children`

## `level`

```rust
pub fn level(&self) -> Level
```

`impl Diagnostic`. Nightly-only: `proc_macro_diagnostic`.

Returns the diagnostic `level` for `self`.

## `set_level`

```rust
pub fn set_level(&mut self, level: Level)
```

`impl Diagnostic`. Nightly-only: `proc_macro_diagnostic`.

Sets the level in `self` to `level`.

## `message`

```rust
pub fn message(&self) -> &str
```

`impl Diagnostic`. Nightly-only: `proc_macro_diagnostic`.

Returns the message in `self`.

## `set_message`

```rust
pub fn set_message<T: Into<String>>(&mut self, message: T)
```

`impl Diagnostic`. Nightly-only: `proc_macro_diagnostic`.

Sets the message in `self` to `message`.

## `spans`

```rust
pub fn spans(&self) -> &[Span]
```

`impl Diagnostic`. Nightly-only: `proc_macro_diagnostic`.

Returns the `Span`s in `self`.

## `set_spans`

```rust
pub fn set_spans<S: MultiSpan>(&mut self, spans: S)
```

`impl Diagnostic`. Nightly-only: `proc_macro_diagnostic`.

Sets the `Span`s in `self` to `spans`.

## `children`

```rust
pub fn children(&self) -> Children<'_>
```

`impl Diagnostic`. Nightly-only: `proc_macro_diagnostic`.

Returns an iterator over the children diagnostics of `self`.

Source: [`diagnostic.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/proc_macro/src/diagnostic.rs#L121).
