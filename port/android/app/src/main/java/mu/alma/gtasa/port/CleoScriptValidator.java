package mu.alma.gtasa.port;

import java.io.File;
import java.io.FileInputStream;
import java.io.IOException;

/**
 * Inspects CLEO script bytecode (.cs, .csa, .csi) and ARM64 native plugins (.so)
 * to report realistic compatibility with the ARM64 Android PC port before launch.
 */
final class CleoScriptValidator {

    enum Status {
        COMPATIBLE,
        PARTIAL,
        INCOMPATIBLE_X86,
        INVALID
    }

    static final class Result {
        final Status status;
        final String summary;

        Result(Status status, String summary) {
            this.status = status;
            this.summary = summary;
        }
    }

    private CleoScriptValidator() {
    }

    static Result validateFile(File file) {
        String lower = file.getName().toLowerCase();
        if (lower.endsWith(".fxt")) {
            return new Result(Status.COMPATIBLE, "FXT text table");
        }
        if (lower.endsWith(".so")) {
            return validateElfPlugin(file);
        }
        if (lower.endsWith(".cs") || lower.endsWith(".csa") || lower.endsWith(".csi")) {
            return validateScmScript(file);
        }
        return new Result(Status.INVALID, "Unsupported file type");
    }

    private static Result validateElfPlugin(File file) {
        byte[] hdr = new byte[20];
        try (FileInputStream fis = new FileInputStream(file)) {
            int n = fis.read(hdr);
            if (n < 20)
                return new Result(Status.INVALID, "Truncated binary");
        } catch (IOException e) {
            return new Result(Status.INVALID, "Unreadable file");
        }
        // PE ("MZ") -> Windows x86 ASI/DLL
        if (hdr[0] == 'M' && hdr[1] == 'Z')
            return new Result(Status.INCOMPATIBLE_X86, "Windows x86 PE binary (cannot run on ARM64)");
        // ELF magic: 0x7F 'E' 'L' 'F', class=2 (64-bit), e_machine=183 (EM_AARCH64)
        if (hdr[0] == 0x7f && hdr[1] == 'E' && hdr[2] == 'L' && hdr[3] == 'F') {
            int elfClass = hdr[4] & 0xFF;
            int machine = (hdr[18] & 0xFF) | ((hdr[19] & 0xFF) << 8);
            if (elfClass == 2 && machine == 183)
                return new Result(Status.COMPATIBLE, "ARM64 ELF plugin");
            return new Result(Status.INCOMPATIBLE_X86, "Non-ARM64 ELF (machine=" + machine + ")");
        }
        return new Result(Status.INVALID, "Unknown binary format");
    }

    /**
     * Scans the SCM/CLEO bytecode header & opcode stream for x86 memory/DLL opcodes
     * (0x0A8C write_memory, 0x0A8D read_memory, 0x0AA2..0x0AA8 Win32 calls).
     * Note: SCM bytecode has variable-length opcodes, so we scan conservatively for
     * known patterns and flag if any x86-only opcodes appear.
     */
    private static Result validateScmScript(File file) {
        long len = file.length();
        if (len < 4)
            return new Result(Status.INVALID, "Empty or truncated script");
        if (len > 4 * 1024 * 1024)
            return new Result(Status.INVALID, "Script exceeds 4 MB limit");

        byte[] data = new byte[(int) Math.min(len, 256 * 1024)];
        try (FileInputStream fis = new FileInputStream(file)) {
            int off = 0;
            while (off < data.length) {
                int r = fis.read(data, off, data.length - off);
                if (r <= 0)
                    break;
                off += r;
            }
        } catch (IOException e) {
            return new Result(Status.INVALID, "Unreadable script");
        }

        // Heuristic scan of 2-byte aligned opcode candidates in the first 256 KB
        boolean hasX86Mem = false;
        boolean hasWin32Dll = false;
        boolean hasCleoOps = false;
        for (int i = 0; i + 1 < data.length; i += 2) {
            int op = ((data[i] & 0xFF) | ((data[i + 1] & 0xFF) << 8)) & 0x7FFF;
            if (op == 0x0A8C || op == 0x0A8D) {
                // Verify plausible argument type tag follows (1..6)
                if (i + 2 < data.length && (data[i + 2] & 0xFF) >= 1 && (data[i + 2] & 0xFF) <= 6)
                    hasX86Mem = true;
            } else if (op >= 0x0AA2 && op <= 0x0AA8) {
                if (i + 2 < data.length && (data[i + 2] & 0xFF) >= 1 && (data[i + 2] & 0xFF) <= 16)
                    hasWin32Dll = true;
            } else if (op >= 0x0A8E && op <= 0x0B1B) {
                hasCleoOps = true;
            }
        }

        if (hasWin32Dll)
            return new Result(Status.INCOMPATIBLE_X86, "Uses Win32 DLL/call_function opcodes (0x0AA2..0x0AA8)");
        if (hasX86Mem)
            return new Result(Status.PARTIAL, "May use x86 memory read/write (0x0A8C/0x0A8D will be blocked safely)");
        if (hasCleoOps)
            return new Result(Status.COMPATIBLE, "CLEO script (ARM64 runtime supported)");
        return new Result(Status.COMPATIBLE, "Standard SCM/CLEO script");
    }
}
