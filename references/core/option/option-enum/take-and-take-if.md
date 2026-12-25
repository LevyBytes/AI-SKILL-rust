# `Option`: `take` and `take_if`

## `take`

```rust
pub const fn take(&mut self) -> Option<T>
```

`impl<T> Option<T>`. Stable since 1.0.0; const since 1.83.0.

Takes the value out of the option, leaving a [`None`](option-enum.md) in its place.

### Examples

```rust
let mut x = Some(2);
let y = x.take();
assert_eq!(x, None);
assert_eq!(y, Some(2));

let mut x: Option<u32> = None;
let y = x.take();
assert_eq!(x, None);
assert_eq!(y, None);
```

## `take_if`

```rust
pub fn take_if<P>(&mut self, predicate: P) -> Option<T>
where
    P: FnOnce(&mut T) -> bool,
```

`impl<T> Option<T>`. Stable since 1.80.0; const is nightly-only: `const_option_ops`.

Takes the value out of the option, but only if the predicate evaluates to
`true` on a mutable reference to the value.

In other words, replaces `self` with `None` if the predicate returns `true`.
This method operates similar to [`Option::take`](#take) but conditional.

### Examples

```rust
let mut x = Some(42);

let prev = x.take_if(|v| if *v == 42 {
    *v += 1;
    false
} else {
    false
});
assert_eq!(x, Some(43));
assert_eq!(prev, None);

let prev = x.take_if(|v| *v == 43);
assert_eq!(x, None);
assert_eq!(prev, Some(43));
```

Source: [`option.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/option.rs#L1902).
