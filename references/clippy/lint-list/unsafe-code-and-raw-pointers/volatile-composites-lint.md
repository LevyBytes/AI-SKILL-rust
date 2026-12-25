# `clippy::volatile_composites` (nursery)

Group: `clippy::nursery`. Default level: allow. Added in: 1.92.0.

Message: warn about volatile read/write applied to composite types

## What it does

This lint warns when volatile load/store operations
(`write_volatile`/`read_volatile`) are applied to composite types.

## Why is this bad?

Volatile operations are typically used with memory mapped IO devices,
where the precise number and ordering of load and store instructions is
important because they can have side effects. This is well defined for
primitive types like `u32`, but less well defined for structures and
other composite types. In practice it's implementation defined, and the
behavior can be rustc-version dependent.

As a result, code should only apply `write_volatile`/`read_volatile` to
primitive types to be fully well-defined.

## Example

```rust,no_run
struct MyDevice {
    addr: usize,
    count: usize
}

fn start_device(device: *mut MyDevice, addr: usize, count: usize) {
    unsafe {
        device.write_volatile(MyDevice { addr, count });
    }
}
```

Instead, operate on each primtive field individually:

```rust,no_run
struct MyDevice {
    addr: usize,
    count: usize
}

fn start_device(device: *mut MyDevice, addr: usize, count: usize) {
    unsafe {
        (&raw mut (*device).addr).write_volatile(addr);
        (&raw mut (*device).count).write_volatile(count);
    }
}
```

Source: [`volatile_composites.rs`](https://github.com/rust-lang/rust/blob/1.100.1/src/tools/clippy/clippy_lints/src/volatile_composites.rs#L10).
