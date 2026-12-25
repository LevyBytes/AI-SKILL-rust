# Traits implemented by `OsStr`: formatting, iterator and I/O

## Formatting and error traits

```rust
impl Debug for OsStr
```

## Iterator traits

```rust
impl<'a> Extend<&'a OsStr> for OsString
impl<'a> FromIterator<&'a OsStr> for OsString
```

## Other traits

```rust
impl<S: Borrow<OsStr>> Join<&OsStr> for [S]
impl OsStrExt for OsStr
```

Source: [`os_str.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/std/src/ffi/os_str.rs#L116).
