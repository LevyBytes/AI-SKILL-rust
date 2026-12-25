# Integer types: examples of `rotate_right` for `isize`

## `rotate_right` for `isize`

```rust
let n = 0x00000000006e10aaisize;
let m = 0x0aa00000000006e1;

assert_eq!(n.rotate_right(12), m);
assert_eq!(n.rotate_right(1024), n);
```

Source: [`num`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/num/mod.rs#L383).
