# `Request`: `would_be_satisfied_by_value_of` and `would_be_satisfied_by_ref_of`

## `would_be_satisfied_by_value_of`

```rust
pub fn would_be_satisfied_by_value_of<T>(&self) -> bool
where
    T: 'static,
```

`impl<'a> Request<'a>`. Nightly-only: `error_generic_member_access`.

Checks if the `Request` would be satisfied if provided with a
value of the specified type. If the type does not match or has
already been provided, returns false.

### Examples

Checks if a `u8` still needs to be provided and then provides
it.

The full example is in [would-be-satisfied-by-example.rs](../../../../assets/core/would-be-satisfied-by-example.rs), 68 lines.

## `would_be_satisfied_by_ref_of`

```rust
pub fn would_be_satisfied_by_ref_of<T>(&self) -> bool
where
    T: ?Sized + 'static,
```

`impl<'a> Request<'a>`. Nightly-only: `error_generic_member_access`.

Checks if the `Request` would be satisfied if provided with a
reference to a value of the specified type.

If the type does not match or has already been provided, returns false.

### Examples

Checks if a `&str` still needs to be provided and then provides
it.

The full example is in [would-be-satisfied-by-example-two.rs](../../../../assets/core/would-be-satisfied-by-example-two.rs), 68 lines.

Source: [`error.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/error.rs#L835).
