# Integer types: examples of `rotate_left` and `rotate_right` for `u8`, `u16`, `u64` and `usize`

## `rotate_left` for `u8`

```rust
let n = 0x82u8;
let m = 0x0a;

assert_eq!(n.rotate_left(2), m);
assert_eq!(n.rotate_left(1024), n);
```

## `rotate_right` for `u8`

```rust
let n = 0x0au8;
let m = 0x82;

assert_eq!(n.rotate_right(2), m);
assert_eq!(n.rotate_right(1024), n);
```

## `rotate_left` for `u16`

```rust
let n = 0xa003u16;
let m = 0x003a;

assert_eq!(n.rotate_left(4), m);
assert_eq!(n.rotate_left(1024), n);
```

## `rotate_right` for `u16`

```rust
let n = 0x003au16;
let m = 0xa003;

assert_eq!(n.rotate_right(4), m);
assert_eq!(n.rotate_right(1024), n);
```

## `rotate_right` for `u64`

```rust
let n = 0x00000000006e10aau64;
let m = 0x0aa00000000006e1;

assert_eq!(n.rotate_right(12), m);
assert_eq!(n.rotate_right(1024), n);
```

## `rotate_right` for `usize`

```rust
let n = 0x00000000006e10aausize;
let m = 0x0aa00000000006e1;

assert_eq!(n.rotate_right(12), m);
assert_eq!(n.rotate_right(1024), n);
```

Source: [`num`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/num/mod.rs#L383).
