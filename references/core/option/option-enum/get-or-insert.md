# `Option`: `get_or_insert`, `get_or_insert_with` and `get_or_insert_default`

## `get_or_insert`

```rust
pub fn get_or_insert(&mut self, value: T) -> &mut T
```

`impl<T> Option<T>`. Stable since 1.20.0; const is nightly-only: `const_option_ops`.

Inserts `value` into the option if it is [`None`](option-enum.md), then
returns a mutable reference to the contained value.

See also [`Option::insert`](insert.md), which updates the value even if
the option already contains [`Some`](option-enum.md).

### Examples

```rust
let mut x = None;

{
    let y: &mut u32 = x.get_or_insert(5);
    assert_eq!(y, &5);

    *y = 7;
}

assert_eq!(x, Some(7));
```

## `get_or_insert_default`

```rust
pub fn get_or_insert_default(&mut self) -> &mut T
where
    T: Default,
```

`impl<T> Option<T>`. Stable since 1.83.0; const is nightly-only: `const_option_ops`.

Inserts the default value into the option if it is [`None`](option-enum.md), then
returns a mutable reference to the contained value.

### Examples

```rust
let mut x = None;

{
    let y: &mut u32 = x.get_or_insert_default();
    assert_eq!(y, &0);

    *y = 7;
}

assert_eq!(x, Some(7));
```

## `get_or_insert_with`

```rust
pub fn get_or_insert_with<F>(&mut self, f: F) -> &mut T
where
    F: FnOnce() -> T,
```

`impl<T> Option<T>`. Stable since 1.20.0; const is nightly-only: `const_option_ops`.

Inserts a value computed from `f` into the option if it is [`None`](option-enum.md),
then returns a mutable reference to the contained value.

### Examples

```rust
let mut x = None;

{
    let y: &mut u32 = x.get_or_insert_with(|| 5);
    assert_eq!(y, &5);

    *y = 7;
}

assert_eq!(x, Some(7));
```

Source: [`option.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/option.rs#L1753).
