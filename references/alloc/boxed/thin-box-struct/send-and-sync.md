# `ThinBox`: when it is `Send` and `Sync`

## `Send` for `ThinBox<T>`

```rust
impl<T: ?Sized + Send> Send for ThinBox<T>
```

Nightly-only: `thin_box`.

`ThinBox<T>` is `Send` if `T` is `Send` because the data is owned.

## `Sync` for `ThinBox<T>`

```rust
impl<T: ?Sized + Sync> Sync for ThinBox<T>
```

Nightly-only: `thin_box`.

`ThinBox<T>` is `Sync` if `T` is `Sync` because the data is owned.

Source: [`thin.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/alloc/src/boxed/thin.rs#L47).
