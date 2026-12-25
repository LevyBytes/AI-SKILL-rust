# Traits implemented by `Child`, and its conversion into `OwnedHandle`

## `From<Child>` for `OwnedHandle`

```rust
impl From<Child> for OwnedHandle {
    fn from(child: Child) -> OwnedHandle;
}
```

Stable since 1.63.0. Available with `cfg(windows)`.

Takes ownership of a [`Child`](child-struct.md)'s process handle.

## Every implemented trait

### Conversion traits

```rust
impl From<Child> for OwnedHandle
```

### Formatting and error traits

```rust
impl Debug for Child
```

### Other traits

```rust
impl ChildExt for Child
impl AsRawHandle for Child
impl AsHandle for Child
impl IntoRawHandle for Child
```

Source: [`process.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/std/src/os/windows/process.rs#L59), [`process.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/std/src/process.rs).
