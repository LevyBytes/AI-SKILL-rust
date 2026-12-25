# Tier 3 PowerPC, SPARC and s390x targets

target | std | host | notes
-------|:---:|:----:|-------
[`powerpc-unknown-freebsd`](../bsd-and-unix/unknown-freebsd.md) | ? |  | PowerPC FreeBSD
[`powerpc-unknown-helenos`](../bsd-and-unix/unknown-helenos.md) | ✓ |  | PowerPC HelenOS
[`powerpc-unknown-linux-gnuspe`](../linux/powerpc-unknown-linux-gnuspe.md) | ✓ |  | PowerPC SPE Linux
`powerpc-unknown-linux-musl` | ? |  | PowerPC Linux with musl 1.2.5
[`powerpc-unknown-linux-muslspe`](../linux/powerpc-unknown-linux-muslspe.md) | ? |  | PowerPC SPE Linux with musl 1.2.5
[`powerpc-unknown-netbsd`](../bsd-and-unix/unknown-netbsd-maintainers-and-requirements.md) | ✓ | ✓ | NetBSD 32-bit powerpc systems
[`powerpc-unknown-openbsd`](../bsd-and-unix/powerpc-unknown-openbsd.md) | * |  |
[`powerpc-wrs-vxworks`](../bsd-and-unix/wrs-vxworks.md) | ✓ |  |
[`powerpc-wrs-vxworks-spe`](../bsd-and-unix/wrs-vxworks.md) | ✓ |  |
[`powerpc64-ibm-aix`](../bsd-and-unix/powerpc64-ibm-aix.md) | ? |  | 64-bit AIX (7.2 and newer)
[`powerpc64-sony-ps3`](../bare-metal-and-consoles/powerpc64-sony-ps3.md) | * |  | PowerPC64 (BE) Sony PlayStation 3 (PS3)
[`powerpc64-unknown-freebsd`](../bsd-and-unix/unknown-freebsd.md) | ✓ | ✓ | PPC64 FreeBSD (ELFv2)
[`powerpc64-unknown-linux-gnuelfv2`](../linux/powerpc64-unknown-linux-gnuelfv2.md) | ✓ | ✓ | PPC64 Linux (ELFv2 ABI, kernel 3.2, glibc 2.17)
[`powerpc64-unknown-openbsd`](../bsd-and-unix/unknown-openbsd.md) | ✓ | ✓ | OpenBSD/powerpc64
[`powerpc64-wrs-vxworks`](../bsd-and-unix/wrs-vxworks.md) | ✓ |  |
[`powerpc64le-unknown-freebsd`](../bsd-and-unix/unknown-freebsd.md) | ✓ | ✓ | PPC64LE FreeBSD
[`s390x-unknown-linux-musl`](../linux/s390x-unknown-linux-musl.md) | ✓ |  | S390x Linux (kernel 3.2, musl 1.2.5)
`sparc-unknown-linux-gnu` | ✓ |  | 32-bit SPARC Linux
[`sparc-unknown-none-elf`](../bare-metal-and-consoles/sparc-unknown-none-elf/maintainers-and-requirements.md) | * |  | Bare 32-bit SPARC V7+
[`sparc64-unknown-helenos`](../bsd-and-unix/unknown-helenos.md) | ✓ |  | sparc64 HelenOS
[`sparc64-unknown-netbsd`](../bsd-and-unix/unknown-netbsd-maintainers-and-requirements.md) | ✓ | ✓ | NetBSD/sparc64
[`sparc64-unknown-openbsd`](../bsd-and-unix/unknown-openbsd.md) | ✓ | ✓ | OpenBSD/sparc64

Source: [`platform-support`](https://doc.rust-lang.org/1.100.1/rustc/platform-support.html#tier-3).
