# `proc_macro::Span` struct

`proc_macro::Span`.

```rust
pub struct Span(/* private fields */);
```

Stable since 1.29.0.

A region of source code, along with macro expansion information.

## Trait implementations

```rust
impl MultiSpan for Span
impl Copy for Span
impl Clone for Span
impl !Send for Span
impl !Sync for Span
impl Debug for Span
```

Source: [`proc_macro`](https://github.com/rust-lang/rust/blob/1.100.1/library/proc_macro/src/lib.rs#L602).
