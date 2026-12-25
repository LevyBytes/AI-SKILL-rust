# `u64`: lossless `From` conversions from `char` and into `i128`, `f128` and `AtomicU64`

## `From<u64>` for `i128`

```rust
impl From<u64> for i128 {
    fn from(small: u64) -> Self;
}
```

Stable since 1.26.0; const is nightly-only: `const_convert`.

Converts from [`u64`](../../unsigned-types.md) to [`i128`](../../c-abi-compatibility.md) losslessly.

## `From<u64>` for `f128`

```rust
impl From<u64> for f128 {
    fn from(small: u64) -> Self;
}
```

Nightly-only: `f128`; const is nightly-only: `const_convert`.

Converts from [`u64`](../../unsigned-types.md) to [`f128`](../../../float-types/f128-type.md) losslessly.

## `From<char>` for `u64`

```rust
impl From<char> for u64 {
    fn from(c: char) -> Self;
}
```

Stable since 1.51.0; const is nightly-only: `const_convert`.

Converts a [`char`](../../../char-type/char-type.md) into a [`u64`](../../unsigned-types.md).

### Examples

```rust
let c = '👤';
let u = u64::from(c);

assert!(8 == size_of_val(&u))
```

## `From<u64>` for `AtomicU64`

```rust
impl From<u64> for AtomicU64 {
    fn from(v: u64) -> Self;
}
```

Stable since 1.34.0; const is nightly-only: `const_convert`.

Converts an `u64` into an `AtomicU64`.

Source: [`num.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/convert/num.rs#L196), [`convert.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/char/convert.rs), [`atomic.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/sync/atomic.rs).
