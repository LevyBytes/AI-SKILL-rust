# `std::os::unix::thread`: `JoinHandleExt` and `RawPthread`

## `os::unix::thread` module

Module `std::os::unix::thread`. Stable since 1.9.0.

Unix-specific extensions to primitives in the [`std::thread`](../../thread/the-threading-model.md) module.

## `JoinHandleExt` trait

```rust
pub trait JoinHandleExt
```

`std::os::unix::thread::JoinHandleExt`. Stable since 1.9.0.

Unix-specific extensions to [`JoinHandle`](../../thread/join-handle-struct/join-handle-struct.md).

### `as_pthread_t`

```rust
fn as_pthread_t(&self) -> RawPthread
```

Required. Stable since 1.9.0.

Extracts the raw pthread_t without taking ownership

### `into_pthread_t`

```rust
fn into_pthread_t(self) -> RawPthread
```

Required. Stable since 1.9.0.

Consumes the thread, returning the raw pthread_t

This function **transfers ownership** of the underlying pthread_t to
the caller. Callers are then the unique owners of the pthread_t and
must either detach or join the pthread_t once it's no longer needed.

## `RawPthread` type alias

```rust
pub type RawPthread = pthread_t;
```

`std::os::unix::thread::RawPthread`. Stable since 1.9.0.

Source: [`thread.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/std/src/os/unix/thread.rs).
