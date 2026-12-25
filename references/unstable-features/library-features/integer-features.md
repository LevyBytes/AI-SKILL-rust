# Unstable library features: integers and `NonZero`

A feature without a tracking issue is likely internal to the compiler, not being intended for general use.

| Feature | Items it gates | Tracking issue |
| --- | --- | --- |
| `const_carrying_mul_add` | no public item | [#85532](https://github.com/rust-lang/rust/issues/85532) |
| `const_unsigned_bigint_helpers` | no public item | [#152015](https://github.com/rust-lang/rust/issues/152015) |
| `core_private_bignum` | no public item | none |
| `disjoint_bitor` | `usize::unchecked_disjoint_bitor`, `u128::unchecked_disjoint_bitor`, `u32::unchecked_disjoint_bitor` and 3 more | [#135758](https://github.com/rust-lang/rust/issues/135758) |
| `exact_bitshifts` | `u8::unchecked_shr_exact`, `i8::unchecked_shr_exact`, `usize::shr_exact` and 45 more | [#144336](https://github.com/rust-lang/rust/issues/144336) |
| `exact_div` | `u32::unchecked_div_exact`, `i8::unchecked_div_exact`, `i16::div_exact` and 33 more | [#139911](https://github.com/rust-lang/rust/issues/139911) |
| `funnel_shifts` | `u8::unchecked_funnel_shr`, `usize::unchecked_funnel_shl`, `intrinsics::unchecked_funnel_shr` and 23 more | [#145686](https://github.com/rust-lang/rust/issues/145686) |
| `int_from_ascii` | `NonZero::from_ascii_bytes_radix`, `u8::from_ascii_bytes_radix`, `u16::from_ascii_bytes` and 23 more | [#134821](https://github.com/rust-lang/rust/issues/134821) |
| `int_roundings` | `i8::next_multiple_of`, `i16::div_ceil`, `i32::div_floor` and 27 more | [#88581](https://github.com/rust-lang/rust/issues/88581) |
| `integer_cast_extras` | `i8::strict_cast_unsigned`, `i16::checked_cast_unsigned`, `u128::saturating_cast_signed` and 33 more | [#154650](https://github.com/rust-lang/rust/issues/154650) |
| `integer_casts` | `u8::unchecked_cast_from`, `i32::wrapping_cast_from`, `i64::saturating_cast_from` and 124 more | [#157388](https://github.com/rust-lang/rust/issues/157388) |
| `integer_widen_truncate` | `i8::widen`, `u32::truncate`, `i16::widen` and 45 more | [#154330](https://github.com/rust-lang/rust/issues/154330) |
| `nonzero_bitwise` | `NonZero::to_be`, `NonZero::rotate_left`, `NonZero::from_le` and 5 more | [#128281](https://github.com/rust-lang/rust/issues/128281) |
| `nonzero_from_mut` | `NonZero::from_mut_unchecked`, `NonZero::from_mut` | [#106290](https://github.com/rust-lang/rust/issues/106290) |
| `nonzero_internals` | `u32::NonZeroInner`, `i8::NonZeroInner`, `i128::NonZeroInner` and 12 more | none |
| `nonzero_ops` | `NonZero::unchecked_mul`, `NonZero::unchecked_add` | [#84186](https://github.com/rust-lang/rust/issues/84186) |
| `num_internals` | `num::traits::TruncateTarget`, `num::traits::WidenTarget` | none |
| `signed_bigint_helpers` | `i128::borrowing_sub`, `isize::borrowing_sub`, `i32::carrying_mul_add` and 21 more | [#151989](https://github.com/rust-lang/rust/issues/151989) |
| `temporary_niche_types` | no public item | none |
| `try_from_int_error_kind` | `TryFromIntError::kind` | [#153978](https://github.com/rust-lang/rust/issues/153978) |
| `uint_carryless_mul` | `u128::carryless_mul`, `u32::carrying_carryless_mul`, `u64::widening_carryless_mul` and 14 more | [#152080](https://github.com/rust-lang/rust/issues/152080) |
| `uint_gather_scatter_bits` | `u32::deposit_bits`, `usize::deposit_bits`, `u64::extract_bits` and 9 more | [#149069](https://github.com/rust-lang/rust/issues/149069) |
| `widening_mul` | `u8::widening_mul`, `u32::widening_mul`, `i32::widening_mul` and 5 more | [#152016](https://github.com/rust-lang/rust/issues/152016) |
| `wrapping_int_impl` | `Wrapping::is_power_of_two`, `Wrapping::to_be`, `Wrapping::pow` and 17 more | [#32463](https://github.com/rust-lang/rust/issues/32463) |
| `wrapping_next_power_of_two` | `u16::wrapping_next_power_of_two`, `u8::wrapping_next_power_of_two`, `Wrapping::next_power_of_two` and 4 more | [#32463](https://github.com/rust-lang/rust/issues/32463) |

Source: [The Rust Unstable Book](https://doc.rust-lang.org/1.100.1/unstable-book/library-features.html), generated from source.
