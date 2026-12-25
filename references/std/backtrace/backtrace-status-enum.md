# `std::backtrace::BacktraceStatus` enum

```rust
#[non_exhaustive]
pub enum BacktraceStatus {
    Unsupported,
    Disabled,
    Captured,
}
```

`std::backtrace::BacktraceStatus`. Stable since 1.65.0.

The current status of a backtrace, indicating whether it was captured or
whether it is empty for some other reason.

## Variants

- **`Unsupported`**: Capturing a backtrace is not supported, likely because it's not
  implemented for the current platform.
- **`Disabled`**: Capturing a backtrace has been disabled through either the
  `RUST_LIB_BACKTRACE` or `RUST_BACKTRACE` environment variables.
- **`Captured`**: A backtrace has been captured and the `Backtrace` should print
  reasonable information when rendered.

## Trait implementations

```rust
impl Debug for BacktraceStatus
impl StructuralPartialEq for BacktraceStatus
impl PartialEq for BacktraceStatus
impl Eq for BacktraceStatus
```

Source: [`backtrace.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/std/src/backtrace.rs#L117).
