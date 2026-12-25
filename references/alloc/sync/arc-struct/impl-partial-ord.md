# `Arc`: `partial_cmp`, `<`, `<=`, `>` and `>=` with `PartialOrd`

```rust
impl<T: ?Sized + PartialOrd, A: Allocator> PartialOrd for Arc<T, A> {
    fn partial_cmp(&self, other: &Arc<T, A>) -> Option<Ordering>;
    fn lt(&self, other: &Arc<T, A>) -> bool;
    fn le(&self, other: &Arc<T, A>) -> bool;
    fn gt(&self, other: &Arc<T, A>) -> bool;
    fn ge(&self, other: &Arc<T, A>) -> bool;
}
```

Stable since 1.0.0.

## `partial_cmp`

Partial comparison for two `Arc`s.

The two are compared by calling `partial_cmp()` on their inner values.

### Examples

```rust
use std::sync::Arc;
use std::cmp::Ordering;

let five = Arc::new(5);

assert_eq!(Some(Ordering::Less), five.partial_cmp(&Arc::new(6)));
```

## `lt`

Less-than comparison for two `Arc`s.

The two are compared by calling `<` on their inner values.

### Examples

```rust
use std::sync::Arc;

let five = Arc::new(5);

assert!(five < Arc::new(6));
```

## `le`

'Less than or equal to' comparison for two `Arc`s.

The two are compared by calling `<=` on their inner values.

### Examples

```rust
use std::sync::Arc;

let five = Arc::new(5);

assert!(five <= Arc::new(5));
```

## `gt`

Greater-than comparison for two `Arc`s.

The two are compared by calling `>` on their inner values.

### Examples

```rust
use std::sync::Arc;

let five = Arc::new(5);

assert!(five > Arc::new(4));
```

## `ge`

'Greater than or equal to' comparison for two `Arc`s.

The two are compared by calling `>=` on their inner values.

### Examples

```rust
use std::sync::Arc;

let five = Arc::new(5);

assert!(five >= Arc::new(5));
```

Source: [`sync.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/alloc/src/sync.rs#L3771).
