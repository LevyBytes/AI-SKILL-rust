#![feature(instrument_fn)]

fn main() {
    // Ensure all the early startup occurs before attempting to call this trivial, single-threaded
    // counting function.
    unsafe {
        PROFILING_ENABLED = true;
    }
    println!("main() called");
    unsafe {
        PROFILING_ENABLED = false;
    }
}

// This example is not threadsafe.
pub static mut IN_MCOUNT: isize = 0;
pub static mut PROFILING_ENABLED: bool = false;

#[unsafe(no_mangle)]
#[instrument_fn = "off"]
unsafe extern "C" fn __count_fn(caller: u64, callee: u64) {
    unsafe {
        if IN_MCOUNT == 0 && PROFILING_ENABLED {
            IN_MCOUNT += 1;
            {
                println!("mcount: call from 0x{caller:x} to 0x{callee:x}");
            }
            IN_MCOUNT -= 1;
        }
    }
}

// Define a custom mcount function. This may partially or fully override the glibc
// implementation depending on linker options.
#[unsafe(naked)]
#[unsafe(no_mangle)]
#[cfg(all(target_os = "linux", target_arch = "x86_64"))]
unsafe extern "custom" fn mcount() {
    core::arch::naked_asm!(
        // A simplified version based on the glibc x86-64 mcount wrapper.
        // Save register arguments to the stack, and call the mcount above.
        "push rax",
        "push rcx",
        "push rdx",
        "push rsi",
        "push rdi",
        "push r8",
        "push r9",
        "mov rsi, 56[rsp]",
        "mov rdi, 8[rbp]",
        "call __count_fn",
        "pop r9",
        "pop r8",
        "pop rdi",
        "pop rsi",
        "pop rdx",
        "pop rcx",
        "pop rax",
        "ret",
    )
}

// Supply a custom __fentry__ instead of glibc's. This has the same linker
// restrictions as noted with mcount, but does not require a frame pointer.
#[unsafe(naked)]
#[unsafe(no_mangle)]
#[cfg(all(target_os = "linux", target_arch = "x86_64"))]
unsafe extern "custom" fn __fentry__() {
    core::arch::naked_asm!(
        // __fentry__ is called before any other prologue actions, be careful
        // with stack alignment. The stack slots look something like:
        // [...]
        // [caller return address]
        // [callee return address] <- top of stack
        "sub rsp, 8",
        "push rax",
        "push rcx",
        "push rdx",
        "push rsi",
        "push rdi",
        "push r8",
        "push r9",
        "mov rsi, 64[rsp]",
        "mov rdi, 72[rsp]",
        "call __count_fn",
        "pop r9",
        "pop r8",
        "pop rdi",
        "pop rsi",
        "pop rdx",
        "pop rcx",
        "pop rax",
        "add rsp, 8",
        "ret",
    )
}
