# XSAVE intrinsics

- Open when a context switch writes processor state to a 64-byte aligned area and reads it back. [XSAVE: saving and restoring state with `_xsave` and `_xrstor`](xsave-and-xrstor.md).
- Open when the hardware may optimize how state is saved, or the saved area uses compaction. [XSAVE: optimized and compacted saves with `_xsaveopt` and `_xsavec`](xsaveopt-and-xsavec.md).
- Open when a save or restore includes components that plain `xsave` and `xrstor` leave out. [XSAVE: state components of the `IA32_XSS` MSR with `_xsaves` and `_xrstors`](xsaves-and-xrstors.md).
- Open when an extended control register such as `XFEATURE_ENABLED_MASK` is read or written by number. [XSAVE: extended control registers with `_xgetbv`, `_xsetbv` and `_XCR_XFEATURE_ENABLED_MASK`](xgetbv-and-xsetbv.md).
- Open when filtering these pages by name or keyword. [Topic catalog](topics.json).
