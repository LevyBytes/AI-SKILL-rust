# `NonNull`: why it is not `Send` or `Sync`

## `Send` for `NonNull<T>`

```rust
impl<T: PointeeSized> !Send for NonNull<T>
```

Stable since 1.25.0.

`NonNull` pointers are not `Send` because the data they reference may be aliased.

## `Sync` for `NonNull<T>`

```rust
impl<T: PointeeSized> !Sync for NonNull<T>
```

Stable since 1.25.0.

`NonNull` pointers are not `Sync` because the data they reference may be aliased.

Source: [`non_null.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/ptr/non_null.rs#L86).
