# Integer types: examples of `swap_bytes` for `i8`, `i16`, `i32` and `i128`

## Examples for `i8`

```rust
let n = 0x12i8;

let m = n.swap_bytes();

assert_eq!(m, 0x12);
```

## Examples for `i16`

```rust
let n = 0x1234i16;

let m = n.swap_bytes();

assert_eq!(m, 0x3412);
```

## Examples for `i32`

```rust
let n = 0x12345678i32;

let m = n.swap_bytes();

assert_eq!(m, 0x78563412);
```

## Examples for `i128`

```rust
let n = 0x12345678901234567890123456789012i128;

let m = n.swap_bytes();

assert_eq!(m, 0x12907856341290785634129078563412);
```

Source: [`num`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/num/mod.rs#L383).
