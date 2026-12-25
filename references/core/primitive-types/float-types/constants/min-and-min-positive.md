# Float types: `MIN` and `MIN_POSITIVE`

Written out for `f64`; `f16`, `f32` and `f128` read their own names there. A line that names types limits what follows to them.

## `MIN`

For `f16`:

```rust
pub const MIN: f16 = -6.5504e+4_f16
```

For `f32`:

```rust
pub const MIN: f32 = -3.4028235e+38_f32
```

For `f64`:

```rust
pub const MIN: f64 = -1.7976931348623157e+308_f64
```

For `f128`:

```rust
pub const MIN: f128 = -1.18973149535723176508575932662800702e+4932_f128
```

For `f16` and `f128`:

`impl f16`. Nightly-only: `f16`.

For `f32` and `f64`:

`impl f64`. Stable since 1.43.0.

For all these types:

Smallest finite `f64` value.

Equal to &minus;[`MAX`](max.md#max).

## `MIN_POSITIVE`

For `f16`:

```rust
pub const MIN_POSITIVE: f16 = 6.1035e-5_f16
```

For `f32`:

```rust
pub const MIN_POSITIVE: f32 = 1.1754944e-38_f32
```

For `f64`:

```rust
pub const MIN_POSITIVE: f64 = 2.2250738585072014e-308_f64
```

For `f128`:

```rust
pub const MIN_POSITIVE: f128 = 3.36210314311209350626267781732175260e-4932_f128
```

For `f16` and `f128`:

`impl f16`. Nightly-only: `f16`.

For `f32` and `f64`:

`impl f64`. Stable since 1.43.0.

For all these types:

Smallest positive normal `f64` value.

Equal to 2<sup>[`MIN_EXP`](min-exp-and-max-exp.md#min_exp) &minus; 1</sup>.

Source: [`f16.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/num/f16.rs#L197), [`f32.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/num/f32.rs#L450), [`f64.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/num/f64.rs#L449), [`f128.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/num/f128.rs#L203).
