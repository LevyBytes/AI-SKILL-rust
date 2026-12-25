# Limits on stack and heap use: `stack-size-threshold`, `array-size-threshold`, `future-size-threshold`, `too-large-for-stack`, `unnecessary-box-size` and `vec-box-size-threshold`

## `stack-size-threshold`

The maximum allowed stack size for functions in bytes

**Default Value:** `512000`

**Affected lints:**

* [`large_stack_frames`](../../../lint-list/boxes-and-memory-use/large-stack-frames-lint.md)

## `allow-large-stack-frames-in-tests`

Whether functions inside `#[cfg(test)]` modules or test functions should be checked.

**Default Value:** `true`

**Affected lints:**

* [`large_stack_frames`](../../../lint-list/boxes-and-memory-use/large-stack-frames-lint.md)

## `array-size-threshold`

The maximum allowed size for arrays on the stack

**Default Value:** `16384`

**Affected lints:**

* [`large_const_arrays`](../../../lint-list/constants-and-statics/large-const-arrays-lint.md)
* [`large_stack_arrays`](../../../lint-list/boxes-and-memory-use/large-stack-arrays-lint.md)

## `future-size-threshold`

The maximum byte size a `Future` can have, before it triggers the `clippy::large_futures` lint

**Default Value:** `16384`

**Affected lints:**

* [`large_futures`](../../../lint-list/concurrency-and-async/large-futures-lint.md)

## `too-large-for-stack`

The maximum size of objects (in bytes) that will be linted. Larger objects are ok on the heap

**Default Value:** `200`

**Affected lints:**

* [`boxed_local`](../../../lint-list/boxes-and-memory-use/boxed-local-lint.md)
* [`useless_vec`](../../../lint-list/collections-slices-and-ranges/useless-vec-lint.md)

## `unnecessary-box-size`

The byte size a `T` in `Box<T>` can have, below which it triggers the `clippy::unnecessary_box` lint

**Default Value:** `128`

**Affected lints:**

* [`unnecessary_box_returns`](../../../lint-list/boxes-and-memory-use/unnecessary-box-returns-lint.md)

## `vec-box-size-threshold`

The size of the boxed type in bytes, where boxing in a `Vec` is allowed

**Default Value:** `4096`

**Affected lints:**

* [`vec_box`](../../../lint-list/boxes-and-memory-use/vec-box-lint.md)

Source: [`lint_configuration`](https://doc.rust-lang.org/1.100.1/clippy/lint_configuration.html#stack-size-threshold).
