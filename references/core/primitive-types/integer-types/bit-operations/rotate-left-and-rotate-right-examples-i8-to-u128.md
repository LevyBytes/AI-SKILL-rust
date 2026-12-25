# Integer types: examples of `rotate_left` and `rotate_right` for `i8`, `i16`, `i32`, `i128`, `u32` and `u128`

## `rotate_left` for `i8`

```rust
let n = -0x7ei8;
let m = 0x0a;

assert_eq!(n.rotate_left(2), m);
assert_eq!(n.rotate_left(1024), n);
```

## `rotate_right` for `i8`

```rust
let n = 0x0ai8;
let m = -0x7e;

assert_eq!(n.rotate_right(2), m);
assert_eq!(n.rotate_right(1024), n);
```

## `rotate_left` for `i16`

```rust
let n = -0x5ffdi16;
let m = 0x003a;

assert_eq!(n.rotate_left(4), m);
assert_eq!(n.rotate_left(1024), n);
```

## `rotate_right` for `i16`

```rust
let n = 0x003ai16;
let m = -0x5ffd;

assert_eq!(n.rotate_right(4), m);
assert_eq!(n.rotate_right(1024), n);
```

## `rotate_left` for `i32` and `u32`

```rust
let n = 0x010000b3i32;
let m = 0x0000b301;

assert_eq!(n.rotate_left(8), m);
assert_eq!(n.rotate_left(1024), n);
```

## `rotate_right` for `i32` and `u32`

```rust
let n = 0x0000b301i32;
let m = 0x010000b3;

assert_eq!(n.rotate_right(8), m);
assert_eq!(n.rotate_right(1024), n);
```

## `rotate_left` for `i128` and `u128`

```rust
let n = 0x13f40000000000000000000000004f76i128;
let m = 0x0000000000000000000000004f7613f4;

assert_eq!(n.rotate_left(16), m);
assert_eq!(n.rotate_left(1024), n);
```

## `rotate_right` for `i128` and `u128`

```rust
let n = 0x0000000000000000000000004f7613f4i128;
let m = 0x13f40000000000000000000000004f76;

assert_eq!(n.rotate_right(16), m);
assert_eq!(n.rotate_right(1024), n);
```

Source: [`num`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/num/mod.rs#L383).
