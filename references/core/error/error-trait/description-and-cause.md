# `Error`: deprecated `description` and `cause`

## `description`

```rust
fn description(&self) -> &str
```

Provided. Stable since 1.0.0. Deprecated since 1.42.0: use the Display impl or to_string().

```rust
if let Err(e) = "xc".parse::<u32>() {
    // Print `e` itself, no need for description().
    eprintln!("Error: {e}");
}
```

## `cause`

```rust
fn cause(&self) -> Option<&dyn Error>
```

Provided. Stable since 1.0.0. Deprecated since 1.33.0: replaced by Error::source, which can support downcasting.

Source: [`error.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/error.rs#L137).
