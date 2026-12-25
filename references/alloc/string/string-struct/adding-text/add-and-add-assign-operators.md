# `String`: concatenating with the `+` and `+=` operators

## `Add<&str>` for `String`

```rust
impl Add<&str> for String
```

Stable since 1.0.0.

Implements the `+` operator for concatenating two strings.

This consumes the `String` on the left-hand side and re-uses its buffer (growing it if
necessary). This is done to avoid allocating a new `String` and copying the entire contents on
every operation, which would lead to *O*(*n*^2) running time when building an *n*-byte string by
repeated concatenation.

The string on the right-hand side is only borrowed; its contents are copied into the returned
`String`.

### Examples

Concatenating two `String`s takes the first by value and borrows the second:

```rust
let a = String::from("hello");
let b = String::from(" world");
let c = a + &b;
// `a` is moved and can no longer be used here.
```

If you want to keep using the first `String`, you can clone it and append to the clone instead:

```rust
let a = String::from("hello");
let b = String::from(" world");
let c = a.clone() + &b;
// `a` is still valid here.
```

Concatenating `&str` slices can be done by converting the first to a `String`:

```rust
let a = "hello";
let b = " world";
let c = a.to_string() + b;
```

## `AddAssign<&str>` for `String`

```rust
impl AddAssign<&str> for String
```

Stable since 1.12.0.

Implements the `+=` operator for appending to a `String`.

This has the same behavior as the [`push_str`](push-and-push-str.md#push_str) method.

Source: [`string.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/alloc/src/string.rs#L2849).
