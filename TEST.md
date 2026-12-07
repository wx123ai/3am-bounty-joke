# How this entry was checked

## Compile

```bash
python3 -m py_compile main.py
```

Finishes silently, with no errors.

## Run twice, compare bytes

```bash
rm -rf /tmp/out-3am-1 /tmp/out-3am-2
PYTHONDONTWRITEBYTECODE=1 MAKEFUN_OUTPUT_DIR=/tmp/out-3am-1 python3 main.py
PYTHONDONTWRITEBYTECODE=1 MAKEFUN_OUTPUT_DIR=/tmp/out-3am-2 python3 main.py
cmp /tmp/out-3am-1/entry.txt /tmp/out-3am-2/entry.txt
```

`cmp` stays quiet: the two outputs are byte-identical. `main.py`
writes a fixed string only — no clock, no random numbers, no
downloads — so the same source always yields the same text.

## Gate

```bash
python3 -c "t=open('/tmp/out-3am-1/entry.txt',encoding='utf-8').read(); print(len(t), repr(t))"
wc -c /tmp/out-3am-1/entry.txt
```

The entry is one line, 116 characters (116 bytes), inside the
required 1–140 character range, with no trailing newline.
