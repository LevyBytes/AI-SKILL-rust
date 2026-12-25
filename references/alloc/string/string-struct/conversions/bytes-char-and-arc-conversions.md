# `String`: `From` into `Vec<u8>` and `Arc<str>`, and `From<char>`

## `From<String>` for `Vec<u8>`

```rust
impl From<String> for Vec<u8> {
    fn from(string: String) -> Vec<u8>;
}
```

Stable since 1.14.0.

Converts the given [`String`](../string-struct.md) to a vector [`Vec`](../../../vec/vec-struct/vec-struct.md) that holds values of type [`u8`](../../../../core/primitive-types/integer-types/unsigned-types.md).

### Examples

```rust
let s1 = String::from("hello world");
let v1 = Vec::from(s1);

for b in v1 {
    println!("{b}");
}
```

## `From<char>` for `String`

```rust
impl From<char> for String {
    fn from(c: char) -> Self;
}
```

Stable since 1.46.0.

Allocates an owned [`String`](../string-struct.md) from a single character.

### Example

```rust
let c: char = 'a';
let s: String = String::from(c);
assert_eq!("a", &s[..]);
```

## `From<String>` for `Arc<str>`

```rust
impl From<String> for Arc<str> {
    fn from(v: String) -> Arc<str>;
}
```

Stable since 1.21.0.

Allocates a reference-counted `str` and copies `v` into it.

### Example

```rust
# use std::sync::Arc;
let unique: String = "eggplant".to_owned();
let shared: Arc<str> = Arc::from(unique);
assert_eq!("eggplant", &shared[..]);
```

Source: [`string.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/alloc/src/string.rs#L3380), [`sync.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/alloc/src/sync.rs).
