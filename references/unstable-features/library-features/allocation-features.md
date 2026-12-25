# Unstable library features: allocation and layout

A feature without a tracking issue is likely internal to the compiler, not being intended for general use.

| Feature | Items it gates | Tracking issue |
| --- | --- | --- |
| `alloc_error_hook` | `alloc::set_alloc_error_hook`, `alloc::take_alloc_error_hook` | [#51245](https://github.com/rust-lang/rust/issues/51245) |
| `alloc_internals` | no public item | none |
| `const_alloc_error` | no public item | [#92523](https://github.com/rust-lang/rust/issues/92523) |
| `const_heap` | `Vec::const_make_global` | [#79597](https://github.com/rust-lang/rust/issues/79597) |
| `liballoc_internals` | `intrinsics`, `intrinsics::write_box_via_move` | none |
| `ptr_alignment_type` | `Layout::adjust_alignment_to`, `Alignment::try_from`, `Alignment::hash` and 26 more | [#102070](https://github.com/rust-lang/rust/issues/102070) |
| `raw_vec_internals` | no public item | none |

Source: [The Rust Unstable Book](https://doc.rust-lang.org/1.100.1/unstable-book/library-features.html), generated from source.
