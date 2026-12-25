# Rust 1.95.0 (2026-04-16): Libraries and Stabilized APIs

## Libraries

- [`thread::scope`: document how join interacts with TLS destructors](https://github.com/rust-lang/rust/pull/149482)
- [Speed up `str::contains` on aarch64 targets with `neon` target feature enabled by default](https://github.com/rust-lang/rust/pull/152176)

## Stabilized APIs

- [`MaybeUninit<[T; N]>: From<[MaybeUninit<T>; N]>`](../../core/mem/maybe-uninit-union/maybe-uninit-union.md)
- [`MaybeUninit<[T; N]>: AsRef<[MaybeUninit<T>; N]>`](../../core/mem/maybe-uninit-union/maybe-uninit-union.md)
- [`MaybeUninit<[T; N]>: AsRef<[MaybeUninit<T>]>`](../../core/mem/maybe-uninit-union/maybe-uninit-union.md)
- [`MaybeUninit<[T; N]>: AsMut<[MaybeUninit<T>; N]>`](../../core/mem/maybe-uninit-union/maybe-uninit-union.md)
- [`MaybeUninit<[T; N]>: AsMut<[MaybeUninit<T>]>`](../../core/mem/maybe-uninit-union/maybe-uninit-union.md)
- [`[MaybeUninit<T>; N]: From<MaybeUninit<[T; N]>>`](../../core/mem/maybe-uninit-union/maybe-uninit-union.md)
- [`Cell<[T; N]>: AsRef<[Cell<T>; N]>`](../../core/cell/cell-struct/cell-struct.md)
- [`Cell<[T; N]>: AsRef<[Cell<T>]>`](../../core/cell/cell-struct/cell-struct.md)
- [`Cell<[T]>: AsRef<[Cell<T>]>`](../../core/cell/cell-struct/cell-struct.md)
- [`bool: TryFrom<{integer}>`](../../core/primitive-types/bool-type/bool-type.md)
- [`AtomicPtr::update`](https://doc.rust-lang.org/stable/std/sync/atomic/struct.AtomicPtr.html#method.update)
- [`AtomicPtr::try_update`](https://doc.rust-lang.org/stable/std/sync/atomic/struct.AtomicPtr.html#method.try_update)
- [`AtomicBool::update`](https://doc.rust-lang.org/stable/std/sync/atomic/struct.AtomicBool.html#method.update)
- [`AtomicBool::try_update`](https://doc.rust-lang.org/stable/std/sync/atomic/struct.AtomicBool.html#method.try_update)
- [`AtomicIn::update`](https://doc.rust-lang.org/stable/std/sync/atomic/struct.AtomicIsize.html#method.update)
- [`AtomicIn::try_update`](https://doc.rust-lang.org/stable/std/sync/atomic/struct.AtomicIsize.html#method.try_update)
- [`AtomicUn::update`](https://doc.rust-lang.org/stable/std/sync/atomic/struct.AtomicUsize.html#method.update)
- [`AtomicUn::try_update`](https://doc.rust-lang.org/stable/std/sync/atomic/struct.AtomicUsize.html#method.try_update)
- [`cfg_select!`](../../core/macros/cfg-select-macro.md)
- [`mod core::range`](../../core/range/range-module.md)
- [`core::range::RangeInclusive`](../../core/range/range-inclusive-struct/range-inclusive-struct.md)
- [`core::range::RangeInclusiveIter`](../../core/range/range-inclusive-iter-struct.md)
- [`core::hint::cold_path`](../../core/hint/cold-path-function.md)
- [`<*const T>::as_ref_unchecked`](../../core/primitive-types/pointer-type/null-and-references/as-ref-unchecked-and-as-mut-unchecked.md)
- [`<*mut T>::as_ref_unchecked`](../../core/primitive-types/pointer-type/null-and-references/as-ref-unchecked-and-as-mut-unchecked.md)
- [`<*mut T>::as_mut_unchecked`](../../core/primitive-types/pointer-type/null-and-references/as-ref-unchecked-and-as-mut-unchecked.md#as_mut_unchecked)
- [`Vec::push_mut`](../../alloc/vec/vec-struct/adding-elements/push-and-push-mut.md#push_mut)
- [`Vec::insert_mut`](../../alloc/vec/vec-struct/adding-elements/insert-and-insert-mut.md#insert_mut)
- [`VecDeque::push_front_mut`](../../alloc/collections/vec-deque/vec-deque-struct/adding-elements/push-front-and-push-front-mut.md#push_front_mut)
- [`VecDeque::push_back_mut`](../../alloc/collections/vec-deque/vec-deque-struct/adding-elements/push-back-and-push-back-mut.md#push_back_mut)
- [`VecDeque::insert_mut`](../../alloc/collections/vec-deque/vec-deque-struct/adding-elements/insert-and-insert-mut.md#insert_mut)
- [`LinkedList::push_front_mut`](../../alloc/collections/linked-list/linked-list-struct/push-front-and-push-front-mut.md#push_front_mut)
- [`LinkedList::push_back_mut`](../../alloc/collections/linked-list/linked-list-struct/push-back-and-push-back-mut.md#push_back_mut)
- [`Layout::dangling_ptr`](../../core/alloc/layout-struct/dangling-ptr.md)
- [`Layout::repeat`](../../core/alloc/layout-struct/array-repeat-and-repeat-packed.md#repeat)
- [`Layout::repeat_packed`](../../core/alloc/layout-struct/array-repeat-and-repeat-packed.md#repeat_packed)
- [`Layout::extend_packed`](../../core/alloc/layout-struct/extend-and-extend-packed.md#extend_packed)
- [`core::arch::aarch64::__jcvt`](../../core/arch/aarch64/neon/convert/jcvt-javascript-to-int32.md)

These previously stable APIs are now stable in const contexts:

- [`fmt::from_fn`](../../core/fmt/from-fn.md)
- [`ControlFlow::is_break`](../../core/ops/early-return/control-flow-enum/is-break-and-is-continue.md#is_break)
- [`ControlFlow::is_continue`](../../core/ops/early-return/control-flow-enum/is-break-and-is-continue.md#is_continue)

Source: [`RELEASES.md`](https://github.com/rust-lang/rust/blob/1.100.1/RELEASES.md).
