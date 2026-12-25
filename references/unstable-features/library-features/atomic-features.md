# Unstable library features: atomics

A feature without a tracking issue is likely internal to the compiler, not being intended for general use.

| Feature | Items it gates | Tracking issue |
| --- | --- | --- |
| `atomic_internals` | `sync::atomic::private::Align2`, `u16::Storage`, `u128::Storage` and 18 more | none |
| `atomic_ptr_null` | `Atomic::null` | [#150733](https://github.com/rust-lang/rust/issues/150733) |
| `atomic_volatile` | `Atomic::load_volatile`, `Atomic::store_volatile`, `Atomic::from_ptr_raw` and 2 more | [#158947](https://github.com/rust-lang/rust/issues/158947) |
| `const_atomic` | no public item | [#160078](https://github.com/rust-lang/rust/issues/160078) |
| `generic_atomic` | `sync::atomic::Atomic` | [#130539](https://github.com/rust-lang/rust/issues/130539) |
| `integer_atomics` | `Atomic::new`, `Atomic::swap`, `AtomicI128::fmt` and 20 more | [#99069](https://github.com/rust-lang/rust/issues/99069) |

Source: [The Rust Unstable Book](https://doc.rust-lang.org/1.100.1/unstable-book/library-features.html), generated from source.
