# Q4 VM RTOS

A small educational virtual machine with a simple CPU, memory layer, loader,
decoder, executor, and cooperative RTOS scheduler.

## Run

```powershell
python q4_vm/main.py
```

## Test

```powershell
pytest q4_vm/tests
```

## Sample Q4 Assembly

```text
LOAD R0, 4
LOAD R1, 6
ADD R0, R1
PRINT R0
HALT
```

Supported instructions:

- `LOAD <reg>, <value>`
- `MOV <dst>, <src>`
- `ADD <dst>, <src>`
- `SUB <dst>, <src>`
- `JMP <address>`
- `JZ <reg>, <address>`
- `PRINT <reg>`
- `HALT`
