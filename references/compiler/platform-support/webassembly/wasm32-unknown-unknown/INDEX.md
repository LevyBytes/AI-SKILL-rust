# `wasm32-unknown-unknown`

- Open when asking why `std` functions fail on this target, or why C code should use another one. [`wasm32-unknown-unknown`: maintainers and requirements](maintainers-and-requirements.md).
- Open when installing the target with `rustup`, or asking why its tests do not run in CI. [`wasm32-unknown-unknown`: building and testing](building-and-testing.md).
- Open when checking whether `reference-types`, `multivalue` or `bulk-memory` is on, or when an older engine needs a module and a `std` built without them. [`wasm32-unknown-unknown`: conditionally compiling code, Enabled WebAssembly features, and turning them off with `-Ctarget-cpu=mvp`](cfg-and-web-assembly-features.md).
- Open when passing `-Ctarget-feature=+foo` for WebAssembly, or when SIMD instructions remain in a binary built with the `mvp` CPU. [`wasm32-unknown-unknown`: Enabled WebAssembly features: turning single ones on, and those that crates enable per function](enabling-single-features-and-features-in-crates.md).
- Open when panics should be caught in WebAssembly with `-Cpanic=unwind`, `-Zbuild-std` and the exception-handling proposal. [`wasm32-unknown-unknown`: Unwinding](unwinding.md).
- Open when filtering these pages by name or keyword. [Topic catalog](topics.json).
