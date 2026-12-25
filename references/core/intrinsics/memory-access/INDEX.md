# Intrinsics for moving, copying and comparing memory

- Open when the intrinsic side of `mem::forget` appears, or a value must go away with its drop glue unrun. [`std::intrinsics::forget`: skipping a destructor](forget-function.md).
- Open when a block of memory has to be copied or filled with volatile accesses. [Volatile block intrinsics: `volatile_copy_nonoverlapping_memory`, `volatile_copy_memory` and `volatile_set_memory`](volatile-copy-and-volatile-set.md).
- Open when a single value is read or written with a volatile access, also at an unaligned address. [Volatile access intrinsics: `volatile_load`, `volatile_store` and their unaligned forms](volatile-load-and-store.md).
- Open when reading library source that lowers a typed pointer read or write, and wanting to know why it must not be called elsewhere. [`read_via_copy` and `write_via_move`: the intrinsics behind `ptr::read` and `ptr::write`](read-via-copy-and-write-via-move.md).
- Open when a store should hint to the CPU not to keep the data in cache. [`std::intrinsics::nontemporal_store`: writing past the cache](nontemporal-store-function.md).
- Open when arrays or other plain data without padding should be tested for equality as one block. [`std::intrinsics::raw_eq`: comparing the bytes of two values](raw-eq-function.md).
- Open when two memory blocks must be ordered byte by byte, giving a negative, zero or positive number. [`std::intrinsics::compare_bytes`: `memcmp`](compare-bytes-function.md).
- Open when tracing how `mem::swap` exchanges the contents of two places that do not overlap. [`std::intrinsics::typed_swap_nonoverlapping`: swapping two values](typed-swap-nonoverlapping-function.md).
- Open when existing code imports these three from `std::intrinsics`, where they are stable only by accident, and should move to `std::ptr`. [`intrinsics::copy`, `copy_nonoverlapping` and `write_bytes`: aliases of the `ptr` functions](copy-copy-nonoverlapping-and-write-bytes.md).
- Open when filtering these pages by name or keyword. [Topic catalog](topics.json).
