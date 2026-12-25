# Float types: `MIN_10_EXP` and `MAX_10_EXP`

Written out for `f64`; `f16`, `f32` and `f128` read their own names there. A line that names types limits what follows to them.

## `MIN_10_EXP`

For `f16`:

```rust
pub const MIN_10_EXP: i32 = -4
```

For `f32`:

```rust
pub const MIN_10_EXP: i32 = -37
```

For `f64`:

```rust
pub const MIN_10_EXP: i32 = -307
```

For `f128`:

```rust
pub const MIN_10_EXP: i32 = -4_931
```

For `f16` and `f128`:

`impl f16`. Nightly-only: `f16`.

For `f32` and `f64`:

`impl f64`. Stable since 1.43.0.

For all these types:

Minimum x for which 10<sup>x</sup> is normal.

Equal to ceil(log<sub>10</sub> [`MIN_POSITIVE`](min-and-min-positive.md#min_positive)).

## `MAX_10_EXP`

For `f16`:

```rust
pub const MAX_10_EXP: i32 = 4
```

For `f32`:

```rust
pub const MAX_10_EXP: i32 = 38
```

For `f64`:

```rust
pub const MAX_10_EXP: i32 = 308
```

For `f128`:

```rust
pub const MAX_10_EXP: i32 = 4_932
```

For `f16` and `f128`:

`impl f16`. Nightly-only: `f16`.

For `f32` and `f64`:

`impl f64`. Stable since 1.43.0.

For all these types:

Maximum x for which 10<sup>x</sup> is normal.

Equal to floor(log<sub>10</sub> [`MAX`](max.md#max)).

Source: [`f16.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/num/f16.rs#L223), [`f32.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/num/f32.rs#L476), [`f64.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/num/f64.rs#L475), [`f128.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/num/f128.rs#L229).
