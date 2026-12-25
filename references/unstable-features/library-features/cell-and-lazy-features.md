# Unstable library features: cells and one-time initialization

A feature without a tracking issue is likely internal to the compiler, not being intended for general use.

| Feature | Items it gates | Tracking issue |
| --- | --- | --- |
| `cell_get_cloned` | `cell::CloneFromCell`, `Cell::get_cloned` | [#145329](https://github.com/rust-lang/rust/issues/145329) |
| `cell_leak` | `Ref::leak`, `RefMut::leak`, `cell::RefCell::undo_leak` | [#69099](https://github.com/rust-lang/rust/issues/69099) |
| `const_cell_traits` | no public item | [#147787](https://github.com/rust-lang/rust/issues/147787) |
| `const_ref_cell` | no public item | [#137844](https://github.com/rust-lang/rust/issues/137844) |
| `covariant_unsafe_cell` | `cell::covariant_unsafe_cell::CovariantUnsafeCell::get`, `CovariantUnsafeCell::into_inner`, `CovariantUnsafeCell::get_mut` and 4 more | [#159735](https://github.com/rust-lang/rust/issues/159735) |
| `lazy_cell_into_inner` | `LazyCell::into_inner`, `LazyLock::into_inner` | [#125623](https://github.com/rust-lang/rust/issues/125623) |
| `once_cell_get_mut` | `OnceCell::get_mut_or_try_init`, `OnceCell::get_mut_or_init`, `OnceLock::get_mut_or_init` and 1 more | [#121641](https://github.com/rust-lang/rust/issues/121641) |
| `once_cell_new_init` | `OnceCell::new_init` | [#159859](https://github.com/rust-lang/rust/issues/159859) |
| `once_cell_try` | `OnceCell::get_or_try_init`, `OnceLock::get_or_try_init` | [#109737](https://github.com/rust-lang/rust/issues/109737) |
| `once_cell_try_insert` | `OnceCell::try_insert`, `OnceLock::try_insert` | [#116693](https://github.com/rust-lang/rust/issues/116693) |
| `once_lazy_lock_get_unchecked` | `LazyLock::get_unchecked`, `OnceLock::get_unchecked_mut`, `LazyLock::get_unchecked_mut` and 1 more | [#162716](https://github.com/rust-lang/rust/issues/162716) |
| `once_lock_new_init` | `OnceLock::new_init` | [#159860](https://github.com/rust-lang/rust/issues/159860) |
| `refcell_try_map` | `Ref::try_map`, `RefMut::try_map` | [#143801](https://github.com/rust-lang/rust/issues/143801) |
| `sync_unsafe_cell` | `cell::SyncUnsafeCell`, `SyncUnsafeCell::new`, `SyncUnsafeCell::raw_get` and 6 more | [#95439](https://github.com/rust-lang/rust/issues/95439) |

Source: [The Rust Unstable Book](https://doc.rust-lang.org/1.100.1/unstable-book/library-features.html), generated from source.
