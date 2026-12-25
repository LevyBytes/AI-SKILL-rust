# `target_has_atomic` and `target_has_atomic_primitive_alignment`

## `target_has_atomic`

r[cfg.target_has_atomic]

r[cfg.target_has_atomic.def]
Key-value option set for each bit width that the target supports atomic loads, stores, and compare-and-swap operations.

r[cfg.target_has_atomic.stdlib]
When this cfg is present, all of the stable [`core::sync::atomic`](../../core/sync/atomic/atomic-module.md) APIs are available for the relevant atomic width.

r[cfg.target_has_atomic.values]
Possible values:

* `"8"`
* `"16"`
* `"32"`
* `"64"`
* `"128"`
* `"ptr"`

## `target_has_atomic_primitive_alignment`

r[cfg.target_has_atomic_primitive_alignment]

r[cfg.target_has_atomic_primitive_alignment.def]
Key-value option set for each bit width where the [atomic](../../core/sync/atomic/atomic-module.md) type has the same alignment as the corresponding integer type.

> [!NOTE]
> The alignment is usually the same for a given bit width. However, on some targets such as 32-bit x86, 64-bit atomic types such as [`AtomicI64`](../../core/sync/atomic/atomic-i64-and-atomic-u64.md) have an alignment of 8 bytes while `i64` is only aligned to 4 bytes. In this situation, `target_has_atomic_primitive_alignment = "64"` is not set.

r[cfg.target_has_atomic_primitive_alignment.values]
Possible values:

* `"8"`
* `"16"`
* `"32"`
* `"64"`
* `"128"`
* `"ptr"`

Source: [`conditional-compilation`](https://doc.rust-lang.org/1.100.1/reference/conditional-compilation.html#target_has_atomic).
