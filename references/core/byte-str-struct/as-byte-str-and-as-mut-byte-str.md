# `ByteStr`: `as_byte_str` and `as_mut_byte_str`

## `as_byte_str`

```rust
pub const fn as_byte_str(&self) -> &ByteStr
```

`impl ByteStr`. Nightly-only: `bstr`.

Returns the same string as `&ByteStr`.

This method is redundant when used directly on `&ByteStr`, but
it helps dereferencing other "container" types,
for example `Box<ByteStr>` or `Arc<ByteStr>`.

## `as_mut_byte_str`

```rust
pub const fn as_mut_byte_str(&mut self) -> &mut ByteStr
```

`impl ByteStr`. Nightly-only: `bstr`.

Returns the same string as `&mut ByteStr`.

This method is redundant when used directly on `&mut ByteStr`, but
it helps dereferencing other "container" types,
for example `Box<ByteStr>` or `MutexGuard<ByteStr>`.

Source: [`bstr`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/bstr/mod.rs#L80).
