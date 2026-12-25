# `LocalKey`: `with` and `try_with`

## `with`

```rust
pub fn with<F, R>(&'static self, f: F) -> R
where
    F: FnOnce(&T) -> R,
```

`impl<T: 'static> LocalKey<T>`. Stable since 1.0.0.

Acquires a reference to the value in this TLS key.

This will lazily initialize the value if this thread has not referenced
this key yet.

### Panics

This function will `panic!()` if the key currently has its
destructor running, and it **may** panic if the destructor has
previously been run for this thread.

### Examples

```rust
thread_local! {
    pub static STATIC: String = String::from("I am");
}

assert_eq!(
    STATIC.with(|original_value| format!("{original_value} initialized")),
    "I am initialized",
);
```

## `try_with`

```rust
pub fn try_with<F, R>(&'static self, f: F) -> Result<R, AccessError>
where
    F: FnOnce(&T) -> R,
```

`impl<T: 'static> LocalKey<T>`. Stable since 1.26.0.

Acquires a reference to the value in this TLS key.

This will lazily initialize the value if this thread has not referenced
this key yet. If the key has been destroyed (which may happen if this is called
in a destructor), this function may return an [`AccessError`](../access-error-struct.md).

### Panics

This function will still `panic!()` if the key is uninitialized and the
key's initializer panics.

### Examples

```rust
thread_local! {
    pub static STATIC: String = String::from("I am");
}

assert_eq!(
    STATIC.try_with(|original_value| format!("{original_value} initialized")),
    Ok(String::from("I am initialized")),
);
```

Source: [`local.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/std/src/thread/local.rs#L423).
