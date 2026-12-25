# Unstable library features: `MaybeUninit`, dropping and transmutation

A feature without a tracking issue is likely internal to the compiler, not being intended for general use.

| Feature | Items it gates | Tracking issue |
| --- | --- | --- |
| `align_to_uninit_mut` | `[MaybeUninit::align_to_uninit_mut` | [#139062](https://github.com/rust-lang/rust/issues/139062) |
| `cast_maybe_uninit` | `NonNull::cast_init`, `*mut MaybeUninit::cast_init`, `*const MaybeUninit::cast_init` and 3 more | [#145036](https://github.com/rust-lang/rust/issues/145036) |
| `const_drop_guard` | no public item | none |
| `const_drop_in_place` | no public item | [#109342](https://github.com/rust-lang/rust/issues/109342) |
| `const_manually_drop_take` | no public item | [#148773](https://github.com/rust-lang/rust/issues/148773) |
| `forget_unsized` | `mem::forget_unsized` | none |
| `maybe_dangling` | `MaybeDangling::as_mut`, `MaybeDangling::fmt`, `mem::maybe_dangling::MaybeDangling` and 5 more | [#118166](https://github.com/rust-lang/rust/issues/118166) |
| `maybe_uninit_array_assume_init` | `MaybeUninit::array_assume_init` | [#96097](https://github.com/rust-lang/rust/issues/96097) |
| `maybe_uninit_as_bytes` | `[MaybeUninit::as_bytes`, `MaybeUninit::as_bytes`, `[MaybeUninit::as_bytes_mut` and 1 more | [#93092](https://github.com/rust-lang/rust/issues/93092) |
| `maybe_uninit_fill` | `[MaybeUninit::write_with`, `slice::write_filled`, `[MaybeUninit::write_iter` and 1 more | [#117428](https://github.com/rust-lang/rust/issues/117428) |
| `maybe_uninit_uninit_array_transpose` | `MaybeUninit::transpose`, `[MaybeUninit::transpose` | [#96097](https://github.com/rust-lang/rust/issues/96097) |
| `mem_copy_fn` | `mem::copy` | [#98262](https://github.com/rust-lang/rust/issues/98262) |
| `transmutability` | `Assume::VALIDITY`, `mem::transmutability::Assume`, `Assume::Output` and 13 more | [#99571](https://github.com/rust-lang/rust/issues/99571) |
| `transmute_neo` | `mem::transmute_neo` | [#155079](https://github.com/rust-lang/rust/issues/155079) |
| `transmute_prefix` | `mem::transmute_prefix` | [#155079](https://github.com/rust-lang/rust/issues/155079) |

Source: [The Rust Unstable Book](https://doc.rust-lang.org/1.100.1/unstable-book/library-features.html), generated from source.
