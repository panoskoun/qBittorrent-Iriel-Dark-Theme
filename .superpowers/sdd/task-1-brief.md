# Task 1: Update tokens/colors.json (gray-400 + gray-alpha)

**Files:**
- Modify: `tokens/colors.json`

## Steps

- [ ] **Step 1: Read current file to confirm state**

```
cat tokens/colors.json
```

- [ ] **Step 2: Change gray-400 from `#2e2e2e` to `#333333`**

In `tokens/colors.json`, change the line that contains `"400": "#2e2e2e"` to `"400": "#333333"`.

- [ ] **Step 3: Add gray-alpha scale after the gray scale**

In `tokens/colors.json`, after the closing `}` of the `gray` object and before the `"accent"` key, add:

```json
    "gray-alpha": {
      "100": "rgba(255, 255, 255, 0.04)",
      "200": "rgba(255, 255, 255, 0.08)",
      "300": "rgba(255, 255, 255, 0.16)"
    },
```

- [ ] **Step 4: Verify file is valid JSON**

```
python -c "import json; json.load(open('tokens/colors.json')); print('valid')"
```

Expected output: `valid`

- [ ] **Step 5: Commit**

```
git add tokens/colors.json
git commit -m "feat: update gray-400 to #333333, add gray-alpha scale"
```
