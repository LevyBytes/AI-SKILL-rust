# `RefCell`: `Clone` implementation

```rust
impl<T: Clone> Clone for RefCell<T> {
    fn clone(&self) -> RefCell<T>;
    fn clone_from(&mut self, source: &Self);
}
```

Stable since 1.0.0.

## `clone`

### Panics

Panics if the value is currently mutably borrowed.

## `clone_from`

### Panics

Panics if `source` is currently mutably borrowed.

Source: [`cell.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/cell.rs#L1445).
