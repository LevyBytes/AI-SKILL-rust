# `OwnedFd`: `from_raw_fd`

```rust
impl FromRawFd for OwnedFd {
    unsafe fn from_raw_fd(fd: RawFd) -> Self;
}
```

Stable since 1.63.0.

Constructs a new instance of `Self` from the given raw file descriptor.

## Safety

The resource pointed to by `fd` must be open and suitable for assuming
[ownership](../../../io/io-safety.md#io-safety). The resource must not require any cleanup other than `close`.

## Panics

Panics if the raw file descriptor has the value `-1`.

Source: [`owned.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/std/src/os/fd/owned.rs#L180).
