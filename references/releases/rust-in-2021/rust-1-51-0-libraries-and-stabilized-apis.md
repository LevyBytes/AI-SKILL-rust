# Rust 1.51.0 (2021-03-25): Libraries and Stabilized APIs

## Libraries

- [`Box::downcast` is now also implemented for any `dyn Any + Send + Sync` object.](https://github.com/rust-lang/rust/pull/80945)
- [`str` now implements `AsMut<str>`.](https://github.com/rust-lang/rust/pull/80279)
- [`u64` and `u128` now implement `From<char>`.](https://github.com/rust-lang/rust/pull/79502)
- [`Error` is now implemented for `&T` where `T` implements `Error`.](https://github.com/rust-lang/rust/pull/75180)
- [`Poll::{map_ok, map_err}` are now implemented for `Poll<Option<Result<T, E>>>`.](https://github.com/rust-lang/rust/pull/80968)
- [`unsigned_abs` is now implemented for all signed integer types.](https://github.com/rust-lang/rust/pull/80959)
- [`io::Empty` now implements `io::Seek`.](https://github.com/rust-lang/rust/pull/78044)
- [`rc::Weak<T>` and `sync::Weak<T>`'s methods such as `as_ptr` are now implemented for
  `T: ?Sized` types.](https://github.com/rust-lang/rust/pull/80764)
- [`Div` and `Rem` by their `NonZero` variant is now implemented for all unsigned integers.](https://github.com/rust-lang/rust/pull/79134)

## Stabilized APIs

- [`Arc::decrement_strong_count`](../../alloc/sync/arc-struct/raw-pointers/increment-and-decrement-strong-count.md#decrement_strong_count)
- [`Arc::increment_strong_count`](../../alloc/sync/arc-struct/raw-pointers/increment-and-decrement-strong-count.md#increment_strong_count)
- [`Once::call_once_force`](../../std/sync/once-struct/call-once-force.md)
- [`Peekable::next_if_eq`](../../core/iter/adapter-types/peekable-struct/next-if-and-next-if-eq.md#next_if_eq)
- [`Peekable::next_if`](../../core/iter/adapter-types/peekable-struct/next-if-and-next-if-eq.md#next_if)
- [`Seek::stream_position`](../../core/io/seek-trait/stream-position.md)
- [`array::IntoIter`](../../core/array/into-iter-struct/into-iter-struct-and-new.md)
- [`panic::panic_any`](../../std/panic/panic-any-function.md)
- [`ptr::addr_of!`](../../core/ptr/addr-of-macro.md)
- [`ptr::addr_of_mut!`](../../core/ptr/addr-of-mut-macro.md)
- [`slice::fill_with`](../../core/primitive-types/slice-type/filling-and-copying/fill-and-fill-with.md#fill_with)
- [`slice::split_inclusive_mut`](../../core/primitive-types/slice-type/splitting/split-inclusive-and-split-inclusive-mut.md#split_inclusive_mut)
- [`slice::split_inclusive`](../../core/primitive-types/slice-type/splitting/split-inclusive-and-split-inclusive-mut.md#split_inclusive)
- [`slice::strip_prefix`](../../core/primitive-types/slice-type/searching/strip-prefix-and-strip-suffix.md#strip_prefix)
- [`slice::strip_suffix`](../../core/primitive-types/slice-type/searching/strip-prefix-and-strip-suffix.md#strip_suffix)
- [`str::split_inclusive`](../../core/primitive-types/str-type/splitting/split-inclusive.md)
- [`sync::OnceState`](../../std/sync/once-state-struct.md)
- [`task::Wake`](../../alloc/task/wake-trait.md)
- [`VecDeque::range`](../../alloc/collections/vec-deque/vec-deque-struct/accessing-elements/range-and-range-mut.md#range)
- [`VecDeque::range_mut`](../../alloc/collections/vec-deque/vec-deque-struct/accessing-elements/range-and-range-mut.md#range_mut)

Source: [`RELEASES.md`](https://github.com/rust-lang/rust/blob/1.100.1/RELEASES.md).
