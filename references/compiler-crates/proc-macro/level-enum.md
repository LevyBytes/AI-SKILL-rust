# `proc_macro::Level` enum

```rust
#[non_exhaustive]
pub enum Level {
    Error,
    Warning,
    Note,
    Help,
}
```

`proc_macro::Level`. Nightly-only: `proc_macro_diagnostic`.

An enum representing a diagnostic level.

## Variants

- **`Error`**: An error.
- **`Warning`**: A warning.
- **`Note`**: A note.
- **`Help`**: A help message.

## Trait implementations

```rust
impl Copy for Level
impl Clone for Level
impl Debug for Level
```

Source: [`diagnostic.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/proc_macro/src/diagnostic.rs#L7).
