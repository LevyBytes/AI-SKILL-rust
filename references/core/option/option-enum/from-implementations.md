# `Option`: `From<T>`, `From<&Option<T>>` and `From<&mut Option<T>>`

## `From<T>` for `Option<T>`

```rust
impl<T> From<T> for Option<T> {
    fn from(val: T) -> Option<T>;
}
```

Stable since 1.12.0; const is nightly-only: `const_convert`.

Moves `val` into a new [`Some`](option-enum.md).

### Examples

```rust
let o: Option<u8> = Option::from(67);

assert_eq!(Some(67), o);
```

## `From<&'a Option<T>>` for `Option<&'a T>`

```rust
impl<'a, T> From<&'a Option<T>> for Option<&'a T> {
    fn from(o: &'a Option<T>) -> Option<&'a T>;
}
```

Stable since 1.30.0; const is nightly-only: `const_convert`.

Converts from `&Option<T>` to `Option<&T>`.

### Examples

Converts an [`Option<String>`](option-enum.md) into an [`Option<usize>`](option-enum.md), preserving
the original. The [`map`](map.md) method takes the `self` argument by value, consuming the original,
so this technique uses `from` to first take an [`Option`](option-enum.md) to a reference
to the value inside the original.

```rust
let s: Option<String> = Some(String::from("Hello, Rustaceans!"));
let o: Option<usize> = Option::from(&s).map(|ss: &String| ss.len());

println!("Can still print s: {s:?}");

assert_eq!(o, Some(18));
```

## `From<&'a mut Option<T>>` for `Option<&'a mut T>`

```rust
impl<'a, T> From<&'a mut Option<T>> for Option<&'a mut T> {
    fn from(o: &'a mut Option<T>) -> Option<&'a mut T>;
}
```

Stable since 1.30.0; const is nightly-only: `const_convert`.

Converts from `&mut Option<T>` to `Option<&mut T>`

### Examples

```rust
let mut s = Some(String::from("Hello"));
let o: Option<&mut String> = Option::from(&mut s);

match o {
    Some(t) => *t = String::from("Hello, Rustaceans!"),
    None => (),
}

assert_eq!(s, Some(String::from("Hello, Rustaceans!")));
```

Source: [`option.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/option.rs#L2366).
