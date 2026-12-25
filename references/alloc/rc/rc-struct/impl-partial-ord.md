# `Rc`: `partial_cmp`, `<`, `<=`, `>` and `>=` with `PartialOrd`

```rust
impl<T: ?Sized + PartialOrd, A: Allocator> PartialOrd for Rc<T, A> {
    fn partial_cmp(&self, other: &Rc<T, A>) -> Option<Ordering>;
    fn lt(&self, other: &Rc<T, A>) -> bool;
    fn le(&self, other: &Rc<T, A>) -> bool;
    fn gt(&self, other: &Rc<T, A>) -> bool;
    fn ge(&self, other: &Rc<T, A>) -> bool;
}
```

Stable since 1.0.0.

## `partial_cmp`

Partial comparison for two `Rc`s.

The two are compared by calling `partial_cmp()` on their inner values.

### Examples

```rust
use std::rc::Rc;
use std::cmp::Ordering;

let five = Rc::new(5);

assert_eq!(Some(Ordering::Less), five.partial_cmp(&Rc::new(6)));
```

## `lt`

Less-than comparison for two `Rc`s.

The two are compared by calling `<` on their inner values.

### Examples

```rust
use std::rc::Rc;

let five = Rc::new(5);

assert!(five < Rc::new(6));
```

## `le`

'Less than or equal to' comparison for two `Rc`s.

The two are compared by calling `<=` on their inner values.

### Examples

```rust
use std::rc::Rc;

let five = Rc::new(5);

assert!(five <= Rc::new(5));
```

## `gt`

Greater-than comparison for two `Rc`s.

The two are compared by calling `>` on their inner values.

### Examples

```rust
use std::rc::Rc;

let five = Rc::new(5);

assert!(five > Rc::new(4));
```

## `ge`

'Greater than or equal to' comparison for two `Rc`s.

The two are compared by calling `>=` on their inner values.

### Examples

```rust
use std::rc::Rc;

let five = Rc::new(5);

assert!(five >= Rc::new(5));
```

Source: [`rc.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/alloc/src/rc.rs#L2802).
