# WebAssembly intrinsics

- Open when a WebAssembly build must turn on `simd128` or `atomics`, or ship binaries for engines without them. [`core::arch::wasm32` module: enabling SIMD and atomics](wasm32-module.md).
- Open when code must abort at once through an instruction that never returns. [WebAssembly trap: `unreachable`](unreachable-trap.md).
- Open when a single-precision number must become whole, going up, down, toward zero or to the closest value. [WebAssembly rounding of an `f32`: `f32_ceil`, `f32_floor`, `f32_trunc` and `f32_nearest`](f32-ceil-f32-floor-f32-trunc-and-f32-nearest.md).
- Open when a double-precision number must become whole, going up, down, toward zero or to the closest value. [WebAssembly rounding of an `f64`: `f64_ceil`, `f64_floor`, `f64_trunc` and `f64_nearest`](f64-ceil-f64-floor-f64-trunc-and-f64-nearest.md).
- Open when `no_std` code needs the root of one float without a math library. [WebAssembly scalar square root: `f32_sqrt` and `f64_sqrt`](f32-sqrt-and-f64-sqrt.md).
- Open when a SIMD signature takes or returns this type and the integer or float lanes it can stand for matter. [WebAssembly vector type: `v128`](v128-type.md).
- Open when an allocator asks how many 64 KiB pages exist or requests additional ones. [WebAssembly linear memory: `memory_size` and `memory_grow`](memory-size-and-memory-grow.md).
- Open when a thread must sleep until another wakes it through a memory address, with an optional timeout. [WebAssembly thread waiting: `memory_atomic_wait32`, `memory_atomic_wait64` and `memory_atomic_notify`](memory-atomic-wait32-wait64-and-notify.md).
- Open when WebAssembly code works on `v128` vectors, from loads and lane access to arithmetic, comparisons and conversions. [WebAssembly SIMD intrinsics](simd128/INDEX.md).
- Open when WebAssembly vector code may accept results that depend on the implementation in edge cases. [WebAssembly relaxed SIMD intrinsics](relaxed-simd/INDEX.md).
- Open when filtering these pages by name or keyword. [Topic catalog](topics.json).
