# RISC-V privileged, hint and hypervisor intrinsics

- Open when code spins on a lock, needs an empty instruction or should stall until an interrupt. [RISC-V idling a hart: `pause`, `nop` and `wfi`](pause-nop-and-wfi.md).
- Open when code was written to memory and the same hart is about to run it. [RISC-V instruction-fetch fence: `fence_i`](fence-i-instruction-fetch.md).
- Open when a kernel changed page tables and stale TLB entries must go, for one address, one address space or everything. [RISC-V supervisor address-translation fence: `sfence_vma`, `sfence_vma_vaddr`, `sfence_vma_asid` and `sfence_vma_all`](sfence-vma-address-translation.md).
- Open when a kernel invalidates translations with `SINVAL.VMA` and needs the fences that order stores before it and page table reads after it. [RISC-V supervisor invalidation with separate fences: `sinval_vma*`, `sfence_w_inval` and `sfence_inval_ir`](sinval-vma-with-sfence-w-inval.md).
- Open when a hypervisor reads data through its virtual machine's own address translation and protection. [RISC-V loads from guest memory: `hlv_b`, `hlv_bu`, `hlv_h`, `hlv_hu` and `hlv_w`](hlv-load-guest-memory.md).
- Open when a hypervisor must decode the code its virtual machine was running, from pages that are executable but perhaps not readable. [RISC-V reads of guest instructions: `hlvx_hu` and `hlvx_wu`](hlvx-read-guest-instructions.md).
- Open when a hypervisor writes data through its virtual machine's own address translation and protection. [RISC-V stores to guest memory: `hsv_b`, `hsv_h` and `hsv_w`](hsv-store-guest-memory.md).
- Open when a hypervisor must order its stores before VS-stage address translation, for one address, one address space or all. [RISC-V hypervisor fence for guest virtual addresses: `hfence_vvma`, `hfence_vvma_vaddr`, `hfence_vvma_asid` and `hfence_vvma_all`](hfence-vvma-guest-virtual.md).
- Open when a hypervisor must order its stores before G-stage address translation, for one address, one virtual machine or all. [RISC-V hypervisor fence for guest physical addresses: `hfence_gvma`, `hfence_gvma_gaddr`, `hfence_gvma_vmid` and `hfence_gvma_all`](hfence-gvma-guest-physical.md).
- Open when code drops the same cached translations as `HFENCE.VVMA`, through the separate invalidation instruction. [RISC-V hypervisor invalidation for guest virtual addresses: `hinval_vvma`, `hinval_vvma_vaddr`, `hinval_vvma_asid` and `hinval_vvma_all`](hinval-vvma-guest-virtual.md).
- Open when code drops the same cached translations as `HFENCE.GVMA`, through the separate invalidation instruction. [RISC-V hypervisor invalidation for guest physical addresses: `hinval_gvma`, `hinval_gvma_gaddr`, `hinval_gvma_vmid` and `hinval_gvma_all`](hinval-gvma-guest-physical.md).
- Open when code must know how the hart currently rounds floats, or what the values of `frm` mean. [RISC-V floating-point rounding mode: `frrm`](frrm-rounding-mode.md).
- Open when filtering these pages by name or keyword. [Topic catalog](topics.json).
