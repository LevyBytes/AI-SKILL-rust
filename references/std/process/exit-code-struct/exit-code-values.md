# `ExitCode`: `SUCCESS`, `FAILURE`, `from` a `u8` and the default

## `SUCCESS`

```rust
pub const SUCCESS: ExitCode
```

`impl ExitCode`. Stable since 1.61.0.

The canonical `ExitCode` for successful termination on this platform.

Note that a `()`-returning `main` implicitly results in a successful
termination, so there's no need to return this from `main` unless
you're also returning other possible codes.

## `FAILURE`

```rust
pub const FAILURE: ExitCode
```

`impl ExitCode`. Stable since 1.61.0.

The canonical `ExitCode` for unsuccessful termination on this platform.

If you're only returning this and `SUCCESS` from `main`, consider
instead returning `Err(_)` and `Ok(())` respectively, which will
return the same codes (but will also `eprintln!` the error).

## `Default` for `ExitCode`

```rust
impl Default for ExitCode
```

Stable since 1.75.0.

The default value is [`ExitCode::SUCCESS`](#success)

## `From<u8>` for `ExitCode`

```rust
impl From<u8> for ExitCode {
    fn from(code: u8) -> Self;
}
```

Stable since 1.61.0.

Constructs an `ExitCode` from an arbitrary u8 value.

Source: [`process.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/std/src/process.rs#L2220).
