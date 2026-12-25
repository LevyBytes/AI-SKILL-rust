# Rust 1.6.0 (2016-01-21): Libraries

* Stabilized APIs:
  [`Read::read_exact`](../../alloc/io/read-trait/read-exact.md),
  [`ErrorKind::UnexpectedEof`](../../core/io/error-kind-enum/error-kind-enum.md) (renamed from `UnexpectedEOF`),
  [`fs::DirBuilder`](../../std/fs/dir-builder-struct.md), [`fs::DirBuilder::new`](../../std/fs/dir-builder-struct.md#new),
  [`fs::DirBuilder::recursive`](../../std/fs/dir-builder-struct.md#recursive), [`fs::DirBuilder::create`](../../std/fs/dir-builder-struct.md#create),
  [`os::unix::fs::DirBuilderExt`](../../std/os/unix/fs/dir-builder-ext-trait.md),
  [`os::unix::fs::DirBuilderExt::mode`](../../std/os/unix/fs/dir-builder-ext-trait.md#mode), [`vec::Drain`](../../alloc/vec/drain-struct/drain-struct.md),
  [`vec::Vec::drain`](../../alloc/vec/vec-struct/removing-elements/drain.md), [`string::Drain`](../../alloc/string/drain-struct.md), [`string::String::drain`](../../alloc/string/string-struct/removing-text/drain.md),
  [`vec_deque::Drain`](../../alloc/collections/vec-deque/drain-struct.md), [`vec_deque::VecDeque::drain`](../../alloc/collections/vec-deque/vec-deque-struct/removing-elements/drain.md),
  [`collections::hash_map::Drain`](../../std/collections/hash-map/drain-struct.md),
  [`collections::hash_map::HashMap::drain`](../../std/collections/hash-map/hash-map-struct/clear-and-drain.md#drain),
  [`collections::hash_set::Drain`](../../std/collections/hash-set/drain-struct.md),
  [`collections::hash_set::HashSet::drain`](../../std/collections/hash-set/hash-set-struct/clear-and-drain.md#drain),
  [`collections::binary_heap::Drain`](../../alloc/collections/binary-heap/drain-struct.md),
  [`collections::binary_heap::BinaryHeap::drain`](../../alloc/collections/binary-heap/binary-heap-struct/drain-and-drain-sorted.md#drain),
  [`Vec::extend_from_slice`](http://doc.rust-lang.org/nightly/collections/vec/struct.Vec.html#method.extend_from_slice) (renamed from `push_all`),
  [`Mutex::get_mut`](../../std/sync/poison/mutex-struct/into-inner-get-mut-and-data-ptr.md#get_mut), [`Mutex::into_inner`](../../std/sync/poison/mutex-struct/into-inner-get-mut-and-data-ptr.md#into_inner), [`RwLock::get_mut`](../../std/sync/poison/rw-lock-struct/into-inner-get-mut-and-data-ptr.md#get_mut),
  [`RwLock::into_inner`](../../std/sync/poison/rw-lock-struct/into-inner-get-mut-and-data-ptr.md#into_inner),
  [`Iterator::min_by_key`](../../core/iter/iterator-trait/folding/max-by-min-by-and-by-key.md#min_by_key) (renamed from `min_by`),
  [`Iterator::max_by_key`](../../core/iter/iterator-trait/folding/max-by-min-by-and-by-key.md#max_by_key) (renamed from `max_by`).
* The [core library](../../core/core-crate.md) is stable, as are most of its APIs.
* [The `assert_eq!` macro supports arguments that don't implement
  `Sized`](https://github.com/rust-lang/rust/pull/29770), such as arrays. In this way it behaves more like
  `assert!`.
* Several timer functions that take duration in milliseconds [are
  deprecated in favor of those that take `Duration`](https://github.com/rust-lang/rust/pull/29604). These
  include `Condvar::wait_timeout_ms`, `thread::sleep_ms`, and
  `thread::park_timeout_ms`.
* The algorithm by which `Vec` reserves additional elements was
  [tweaked to not allocate excessive space](https://github.com/rust-lang/rust/pull/29454) while still growing
  exponentially.
* `From` conversions are [implemented from integers to floats](https://github.com/rust-lang/rust/pull/29129)
  in cases where the conversion is lossless. Thus they are not
  implemented for 32-bit ints to `f32`, nor for 64-bit ints to `f32`
  or `f64`. They are also not implemented for `isize` and `usize`
  because the implementations would be platform-specific. `From` is
  also implemented from `f32` to `f64`.
* `From<&Path>` and `From<PathBuf>` are implemented for `Cow<Path>`.
* `From<T>` is implemented for `Box<T>`, `Rc<T>` and `Arc<T>`.
* `IntoIterator` is implemented for `&PathBuf` and `&Path`.
* [`BinaryHeap` was refactored](https://github.com/rust-lang/rust/pull/29811) for modest performance
  improvements.
* Sorting slices that are already sorted [is 50% faster in some
  cases](https://github.com/rust-lang/rust/pull/29675).

Source: [`RELEASES.md`](https://github.com/rust-lang/rust/blob/1.100.1/RELEASES.md).
