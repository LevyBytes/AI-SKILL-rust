# NVPTX intrinsics for Nvidia GPUs

- Open when Nvidia GPU code needs the import path, target `cfg` and nightly feature of its intrinsics. [`core::arch::nvptx` module](nvptx-module.md).
- Open when a kernel thread must find its position inside its block, or how many threads the block has along an axis. [NVPTX thread index and block size: `_thread_idx_x`, `_y`, `_z` and `_block_dim_x`, `_y`, `_z`](thread-idx-and-block-dim.md).
- Open when a kernel must find which thread block it runs in, or how many blocks the launch has along an axis. [NVPTX block index and grid size: `_block_idx_x`, `_y`, `_z` and `_grid_dim_x`, `_y`, `_z`](block-idx-and-grid-dim.md).
- Open when every thread of a block must reach the same point before any continues. [NVPTX barrier for a thread block: `_syncthreads`](syncthreads-block-barrier.md).
- Open when a kernel allocates memory at run time, or releases it, including from a later kernel launch. [NVPTX device heap: `malloc` and `free`](malloc-and-free.md).
- Open when a kernel must send formatted text to the host, with a format string and a pointer to its arguments. [NVPTX printing from a kernel: `vprintf`](vprintf-formatted-output.md).
- Open when a kernel must stop on an error, with or without reporting a message, file, line and function. [NVPTX aborting a kernel: `trap` and `__assert_fail`](trap-and-assert-fail.md).
- Open when a kernel calculates on two half-precision floats held in one 32-bit register. [NVPTX packed `f16x2` arithmetic](packed/INDEX.md).
- Open when filtering these pages by name or keyword. [Topic catalog](topics.json).
