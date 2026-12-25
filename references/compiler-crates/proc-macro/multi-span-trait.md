# `proc_macro::MultiSpan` trait

```rust
pub trait MultiSpan
```

`proc_macro::MultiSpan`. Nightly-only: `proc_macro_diagnostic`.

Trait implemented by types that can be converted into a set of `Span`s.

## `into_spans`

```rust
fn into_spans(self) -> Vec<Span>
```

Required. Nightly-only: `proc_macro_diagnostic`.

Converts `self` into a `Vec<Span>`.

Source: [`diagnostic.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/proc_macro/src/diagnostic.rs#L20).
