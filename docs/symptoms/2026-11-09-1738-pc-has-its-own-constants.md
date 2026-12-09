# Check Android's constants against the original's data

Folded into docs/decompiling.md#constants-and-data on 2026-11-15.

Family: data

**Symptom:** the code matches but try-func reports `data at X differs: A against B` for a float constant: the instruction
reads the right address, but our constant has another value. Seen in `CCarGenerator::DoInternalProcessing` (`6f34d0`,
#62): Android has `TestCoors.z += 2.0f`, and the original adds 1.0 (`fadd [858624]`, which holds `3f800000`).

**Try:** read the value at the original's address and use it. Android's tuning values aren't always PC's.
