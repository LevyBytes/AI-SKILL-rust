# Float types: examples of `total_cmp` for `f16` and `f128`

## Example for `f16`

```rust
#![feature(f16)]
# #[cfg(target_has_reliable_f16)] {

struct GoodBoy {
    name: &'static str,
    weight: f16,
}

let mut bois = vec![
    GoodBoy { name: "Pucci", weight: 0.1 },
    GoodBoy { name: "Woofer", weight: 99.0 },
    GoodBoy { name: "Yapper", weight: 10.0 },
    GoodBoy { name: "Chonk", weight: f16::INFINITY },
    GoodBoy { name: "Abs. Unit", weight: f16::NAN },
    GoodBoy { name: "Floaty", weight: -5.0 },
];

bois.sort_by(|a, b| a.weight.total_cmp(&b.weight));

// `f16::NAN` could be positive or negative, which will affect the sort order.
if f16::NAN.is_sign_negative() {
    bois.into_iter().map(|b| b.weight)
        .zip([f16::NAN, -5.0, 0.1, 10.0, 99.0, f16::INFINITY].iter())
        .for_each(|(a, b)| assert_eq!(a.to_bits(), b.to_bits()))
} else {
    bois.into_iter().map(|b| b.weight)
        .zip([-5.0, 0.1, 10.0, 99.0, f16::INFINITY, f16::NAN].iter())
        .for_each(|(a, b)| assert_eq!(a.to_bits(), b.to_bits()))
}
# }
```

## Example for `f128`

```rust
#![feature(f128)]

struct GoodBoy {
    name: &'static str,
    weight: f128,
}

let mut bois = vec![
    GoodBoy { name: "Pucci", weight: 0.1 },
    GoodBoy { name: "Woofer", weight: 99.0 },
    GoodBoy { name: "Yapper", weight: 10.0 },
    GoodBoy { name: "Chonk", weight: f128::INFINITY },
    GoodBoy { name: "Abs. Unit", weight: f128::NAN },
    GoodBoy { name: "Floaty", weight: -5.0 },
];

bois.sort_by(|a, b| a.weight.total_cmp(&b.weight));

// `f128::NAN` could be positive or negative, which will affect the sort order.
if f128::NAN.is_sign_negative() {
    bois.into_iter().map(|b| b.weight)
        .zip([f128::NAN, -5.0, 0.1, 10.0, 99.0, f128::INFINITY].iter())
        .for_each(|(a, b)| assert_eq!(a.to_bits(), b.to_bits()))
} else {
    bois.into_iter().map(|b| b.weight)
        .zip([-5.0, 0.1, 10.0, 99.0, f128::INFINITY, f128::NAN].iter())
        .for_each(|(a, b)| assert_eq!(a.to_bits(), b.to_bits()))
}
```

Source: [`f16.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/num/f16.rs#L1423), [`f32.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/num/f32.rs#L1600), [`f64.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/num/f64.rs#L1578), [`f128.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/num/f128.rs#L1437).
