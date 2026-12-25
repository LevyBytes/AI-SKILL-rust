# GPU offload internals

- Open when asking how host and device code are compiled in several passes on top of LLVM's offload project. [`std::offload`: goals and compilation design](how-offload-works.md).
- Open when configuring `rustc` or LLVM with offload enabled and running its tests. [Installation of `std::offload`: rustup component or build from source](installation.md).
- Open when building a sample GPU program with matching clang, rustc and linker passes. [Usage of `std::offload`: compiling and launching a kernel](usage.md).
- Open when editing the generated host and device modules by hand before changing `rustc`. [Contributing to `std::offload`: iterating on LLVM IR](contributing.md).
- Open when filtering these pages by name or keyword. [Topic catalog](topics.json).
