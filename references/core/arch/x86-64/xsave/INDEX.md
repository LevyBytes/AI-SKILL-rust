# XSAVE intrinsics in 64-bit form

- Open when a context switch writes processor state to a 64-byte aligned area and reads it back. [XSAVE: saving and restoring state with `_xsave64` and `_xrstor64`](xsave64-and-xrstor64.md).
- Open when the hardware may optimize how state is saved, or the saved area uses compaction. [XSAVE: optimized and compacted saves with `_xsaveopt64` and `_xsavec64`](xsaveopt64-and-xsavec64.md).
- Open when a save or restore includes components that plain `xsave` and `xrstor` leave out. [XSAVE: state components of the `IA32_XSS` MSR with `_xsaves64` and `_xrstors64`](xsaves64-and-xrstors64.md).
- Open when filtering these pages by name or keyword. [Topic catalog](topics.json).
