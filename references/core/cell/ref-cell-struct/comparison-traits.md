# `RefCell`: comparing with `PartialEq`, `PartialOrd` and `Ord`

## `PartialEq` for `RefCell<T>`

```rust
impl<T: ?Sized + PartialEq> PartialEq for RefCell<T> {
    fn eq(&self, other: &RefCell<T>) -> bool;
}
```

Stable since 1.0.0.

### Panics

Panics if the value in either `RefCell` is currently mutably borrowed.

## `PartialOrd` for `RefCell<T>`

```rust
impl<T: ?Sized + PartialOrd> PartialOrd for RefCell<T> {
    fn partial_cmp(&self, other: &RefCell<T>) -> Option<Ordering>;
    fn lt(&self, other: &RefCell<T>) -> bool;
    fn le(&self, other: &RefCell<T>) -> bool;
    fn gt(&self, other: &RefCell<T>) -> bool;
    fn ge(&self, other: &RefCell<T>) -> bool;
}
```

Stable since 1.10.0.

### `partial_cmp`

#### Panics

Panics if the value in either `RefCell` is currently mutably borrowed.

### `lt`

#### Panics

Panics if the value in either `RefCell` is currently mutably borrowed.

### `le`

#### Panics

Panics if the value in either `RefCell` is currently mutably borrowed.

### `gt`

#### Panics

Panics if the value in either `RefCell` is currently mutably borrowed.

### `ge`

#### Panics

Panics if the value in either `RefCell` is currently mutably borrowed.

## `Ord` for `RefCell<T>`

```rust
impl<T: ?Sized + Ord> Ord for RefCell<T> {
    fn cmp(&self, other: &RefCell<T>) -> Ordering;
}
```

Stable since 1.10.0.

### Panics

Panics if the value in either `RefCell` is currently mutably borrowed.

Source: [`cell.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/cell.rs#L1476).
