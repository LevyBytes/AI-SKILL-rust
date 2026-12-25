# `std::panic::BacktraceStyle`, `set_backtrace_style` and `get_backtrace_style`

## `BacktraceStyle` enum

```rust
#[non_exhaustive]
pub enum BacktraceStyle {
    Short,
    Full,
    Off,
}
```

`std::panic::BacktraceStyle`. Nightly-only: `panic_backtrace_config`.

The configuration for whether and how the default panic hook will capture
and display the backtrace.

### Variants

- **`Short`**: Prints a terser backtrace which ideally only contains relevant
  information.
- **`Full`**: Prints a backtrace with all possible information.
- **`Off`**: Disable collecting and displaying backtraces.

### Trait implementations

```rust
impl Debug for BacktraceStyle
impl Copy for BacktraceStyle
impl Clone for BacktraceStyle
impl StructuralPartialEq for BacktraceStyle
impl PartialEq for BacktraceStyle
impl Eq for BacktraceStyle
```

## `set_backtrace_style`

```rust
pub fn set_backtrace_style(style: BacktraceStyle)
```

`std::panic::set_backtrace_style`. Nightly-only: `panic_backtrace_config`.

Configures whether the default panic hook will capture and display a
backtrace.

The default value for this setting may be set by the `RUST_BACKTRACE`
environment variable; see the details in [`get_backtrace_style`](#get_backtrace_style).

## `get_backtrace_style`

```rust
pub fn get_backtrace_style() -> Option<BacktraceStyle>
```

`std::panic::get_backtrace_style`. Nightly-only: `panic_backtrace_config`.

Checks whether the standard library's panic hook will capture and print a
backtrace.

This function will, if a backtrace style has not been set via
[`set_backtrace_style`](#set_backtrace_style), read the environment variable `RUST_BACKTRACE` to
determine a default value for the backtrace formatting:

The first call to `get_backtrace_style` may read the `RUST_BACKTRACE`
environment variable if `set_backtrace_style` has not been called to
override the default value. After a call to `set_backtrace_style` or
`get_backtrace_style`, any changes to `RUST_BACKTRACE` will have no effect.

`RUST_BACKTRACE` is read according to these rules:

* `0` for `BacktraceStyle::Off`
* `full` for `BacktraceStyle::Full`
* `1` for `BacktraceStyle::Short`
* Other values are currently `BacktraceStyle::Short`, but this may change in
  the future

Returns `None` if backtraces aren't currently supported.

Source: [`panic.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/std/src/panic.rs#L435).
