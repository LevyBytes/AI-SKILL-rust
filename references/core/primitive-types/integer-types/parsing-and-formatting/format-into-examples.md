# Integer types: examples of `format_into` for `i128` and `u128`

## Examples for `i128`

```rust
use core::fmt::NumBuffer;

let n = 0i128;
let mut buf = NumBuffer::new();
assert_eq!(n.format_into(&mut buf), "0");

let n1 = i128::MIN;
assert_eq!(n1.format_into(&mut buf), i128::MIN.to_string());

let n2 = i128::MAX;
assert_eq!(n2.format_into(&mut buf), i128::MAX.to_string());
```

## Examples for `u128`

```rust
use core::fmt::NumBuffer;

let n = 0u128;
let mut buf = NumBuffer::new();
assert_eq!(n.format_into(&mut buf), "0");

let n1 = 32u128;
let mut buf1 = NumBuffer::new();
assert_eq!(n1.format_into(&mut buf1), "32");

let n2 = u128::MAX;
let mut buf2 = NumBuffer::new();
assert_eq!(n2.format_into(&mut buf2), u128::MAX.to_string());
```

Source: [`num.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/fmt/num.rs#L606).
