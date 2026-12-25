# `Option`: `and` and `and_then`

## `and`

```rust
pub fn and<U>(self, optb: Option<U>) -> Option<U>
```

`impl<T> Option<T>`. Stable since 1.0.0; const is nightly-only: `const_option_ops`.

Returns [`None`](option-enum.md) if the option is [`None`](option-enum.md), otherwise returns `optb`.

Arguments passed to `and` are eagerly evaluated; if you are passing the
result of a function call, it is recommended to use [`and_then`](#and_then), which is
lazily evaluated.

### Examples

```rust
let x = Some(2);
let y: Option<&str> = None;
assert_eq!(x.and(y), None);

let x: Option<u32> = None;
let y = Some("foo");
assert_eq!(x.and(y), None);

let x = Some(2);
let y = Some("foo");
assert_eq!(x.and(y), Some("foo"));

let x: Option<u32> = None;
let y: Option<&str> = None;
assert_eq!(x.and(y), None);
```

## `and_then`

```rust
pub fn and_then<U, F>(self, f: F) -> Option<U>
where
    F: FnOnce(T) -> Option<U>,
```

`impl<T> Option<T>`. Stable since 1.0.0; const is nightly-only: `const_option_ops`.

Returns [`None`](option-enum.md) if the option is [`None`](option-enum.md), otherwise calls `f` with the
wrapped value and returns the result.

Some languages call this operation flatmap.

### Examples

```rust
fn sq_then_to_string(x: u32) -> Option<String> {
    x.checked_mul(x).map(|sq| sq.to_string())
}

assert_eq!(Some(2).and_then(sq_then_to_string), Some(4.to_string()));
assert_eq!(Some(1_000_000).and_then(sq_then_to_string), None); // overflowed!
assert_eq!(None.and_then(sq_then_to_string), None);
```

Often used to chain fallible operations that may return [`None`](option-enum.md).

```rust
let arr_2d = [["A0", "A1"], ["B0", "B1"]];

let item_0_1 = arr_2d.get(0).and_then(|row| row.get(1));
assert_eq!(item_0_1, Some(&"A1"));

let item_2_0 = arr_2d.get(2).and_then(|row| row.get(0));
assert_eq!(item_2_0, None);
```

Source: [`option.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/option.rs#L1495).
