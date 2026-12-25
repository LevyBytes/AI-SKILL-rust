# `Option`: `zip` and `zip_with`

## `zip`

```rust
pub fn zip<U>(self, other: Option<U>) -> Option<(T, U)>
```

`impl<T> Option<T>`. Stable since 1.46.0; const is nightly-only: `const_option_ops`.

Makes a tuple of the value in `self` and the value in another `Option`.

If `self` is `Some(s)` and `other` is `Some(o)`, this method returns `Some((s, o))`.
Otherwise, `None` is returned.

### Examples

```rust
let x = Some(1);
let y = Some("hi");
let z = None::<u8>;

assert_eq!(x.zip(y), Some((1, "hi")));
assert_eq!(x.zip(z), None);
```

## `zip_with`

```rust
pub const fn zip_with<U, F, R>(self, other: Option<U>, f: F) -> Option<R>
where
    F: FnOnce(T, U) -> R,
```

`impl<T> Option<T>`. Nightly-only: `option_zip`; const is nightly-only: `const_option_ops`.

Combines the value in `self` with the value in another `Option`, using the function `f`.

If `self` is `Some(s)` and `other` is `Some(o)`, this method returns `Some(f(s, o))`.
Otherwise, `None` is returned.

### Examples

```rust
#![feature(option_zip)]

#[derive(Debug, PartialEq)]
struct Point {
    x: f64,
    y: f64,
}

impl Point {
    fn new(x: f64, y: f64) -> Self {
        Self { x, y }
    }
}

let x = Some(17.5);
let y = Some(42.7);

assert_eq!(x.zip_with(y, Point::new), Some(Point { x: 17.5, y: 42.7 }));
assert_eq!(x.zip_with(None, Point::new), None);
```

Source: [`option.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/option.rs#L1983).
