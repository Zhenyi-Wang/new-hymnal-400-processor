# 批次 08 修改计划报告

## 基本信息
- **批次编号**: batch_08
- **文件范围**: 351-400
- **文件数量**: 50
- **生成时间**: 2026-02-08

## 文件清单

| 文件名 | 状态 | 问题数 |
|--------|------|--------|
| 351_structured.json | 无需修改 | 0 |
| 352_structured.json | 需要修改 | 1 |
| 353_structured.json | 需要修改 | 2 |
| 354_structured.json | 需要修改 | 1 |
| 355_structured.json | 无需修改 | 0 |
| 356_structured.json | 无需修改 | 0 |
| 357_structured.json | 需要修改 | 1 |
| 358_structured.json | 需要修改 | 2 |
| 359_structured.json | 无需修改 | 0 |
| 360_structured.json | 需要修改 | 1 |
| 361_structured.json | 无需修改 | 0 |
| 362_structured.json | 需要修改 | 6 |
| 363_structured.json | 无需修改 | 0 |
| 364_structured.json | 无需修改 | 0 |
| 365_structured.json | 需要修改 | 4 |
| 366_structured.json | 需要修改 | 1 |
| 367_structured.json | 需要修改 | 5 |
| 368_structured.json | 需要修改 | 3 |
| 369_structured.json | 无需修改 | 0 |
| 370_structured.json | 需要修改 | 2 |
| 371_structured.json | 无需修改 | 0 |
| 372_structured.json | 无需修改 | 0 |
| 373_structured.json | 需要修改 | 1 |
| 374_structured.json | 需要修改 | 2 |
| 375_structured.json | 无需修改 | 0 |
| 376_structured.json | 需要修改 | 2 |
| 377_structured.json | 需要修改 | 1 |
| 378_structured.json | 无需修改 | 0 |
| 379_structured.json | 需要修改 | 2 |
| 380_structured.json | 无需修改 | 0 |
| 381_structured.json | 需要备注 | 1 |
| 382_structured.json | 需要修改 | 3 |
| 383_structured.json | 无需修改 | 0 |
| 384_structured.json | 需要修改 | 2 |
| 385_structured.json | 需要修改 | 5 |
| 386_structured.json | 需要修改 | 1 |
| 387_structured.json | 需要备注 | 1 |
| 388_structured.json | 需要备注 | 1 |
| 389_structured.json | 需要修改 | 2 |
| 390_structured.json | 无需修改 | 0 |
| 391_structured.json | 需要修改 | 1 |
| 392_structured.json | 无需修改 | 0 |
| 393_structured.json | 无需修改 | 0 |
| 394_structured.json | 需要修改 | 3 |
| 395_structured.json | 无需修改 | 0 |
| 396_structured.json | 无需修改 | 0 |
| 397_structured.json | 无需修改 | 0 |
| 398_structured.json | 无需修改 | 0 |
| 399_structured.json | 无需修改 | 0 |
| 400_structured.json | 无需修改 | 0 |

## 详细修改清单

### 352_structured.json

#### 问题1：缩写转换
- **位置**: lyrics 字段
- **数量**: 1 处
- **需要修改的内容**:
  ```diff
  - And closely walk with Thee to heav'n.
  + And closely walk with Thee to heaven.
  ```

---

### 353_structured.json

#### 问题1：行内换行空格
- **位置**: lyrics 字段
- **数量**: 2 处
- **需要修改的内容**:
  ```diff
  - Teach us all to give And not count the cost, \n
  + Teach us all to give And not count the cost,\n
  - That we faithfully Do Thy will, O Lord.\n
  + That we faithfully Do Thy will, O Lord.\n
  ```
  **注意**: 第二行实际上没有空格问题，只有第一行有 `\n` 前空格

#### 备注：跨行连字符
- `t'ward` - 可能是缩写形式，需要确认是否转换为 `toward`

---

### 354_structured.json

#### 问题1：缩写转换
- **位置**: lyrics 字段
- **数量**: 1 处
- **需要修改的内容**:
  ```diff
  - Praying for their ev'ry need.
  + Praying for their every need.
  ```

---

### 357_structured.json

#### 问题1：缩写转换
- **位置**: lyrics 字段
- **数量**: 1 处
- **需要修改的内容**:
  ```diff
  - Follow with rev'rent steps the great example
  + Follow with reverent steps the great example
  ```

---

### 358_structured.json

#### 问题1：拼写错误（内容问题，仅供参考）
- **位置**: lyrics 字段
- **数量**: 2 处
- **需要修改的内容**:
  ```diff
  - My we seek to love like God,
  + May we seek to love like God,
  - Waling in His way.
  + Walking in His way.
  ```
  **注意**: 这是内容错误而非格式问题，建议人工校对时修正

---

### 360_structured.json

#### 问题1：缩写转换
- **位置**: lyrics 字段
- **数量**: 1 处
- **需要修改的内容**:
  ```diff
  - Make our earth an Eden,
  - Like the heav'n above.
  + Make our earth an Eden,
  + Like the heaven above.
  ```

---

### 362_structured.json

#### 问题1：行内换行空格
- **位置**: lyrics 字段
- **数量**: 6 处
- **需要修改的内容**:
  ```diff
  - Bringing in the sheaves! \n
  + Bringing in the sheaves!\n
  ```
  (在副歌部分每行重复出现)

---

### 365_structured.json

#### 问题1：行内换行空格
- **位置**: lyrics 字段
- **数量**: 1 处
- **需要修改的内容**:
  ```diff
  - May Thy divine life disclose thro' me, \n
  + May Thy divine life disclose thro' me,\n
  ```

#### 问题2：缩写转换
- **位置**: lyrics 字段
- **数量**: 3 处
- **需要修改的内容**:
  ```diff
  - May Thy divine life disclose thro' me,
  + May Thy divine life disclose through me,
  - And shine for Thee ev'rywhere.
  + And shine for Thee everywhere.
  - Reflect Thy glory o'er land and sea.
  + Reflect Thy glory over land and sea.
  ```

---

### 366_structured.json

#### 问题1：缩写转换
- **位置**: lyrics 字段
- **数量**: 1 处
- **需要修改的内容**:
  ```diff
  - Tho' into one heart alone may fall your song of cheer,
  + Though into one heart alone may fall your song of cheer,
  ```

---

### 367_structured.json

#### 问题1：缩写转换
- **位置**: lyrics 字段
- **数量**: 5 处
- **需要修改的内容**:
  ```diff
  - Work thro' the morning hours;
  + Work through the morning hours;
  - Work 'mid springing flow'rs.
  + Work 'mid springing flowers.
  - Give ev'ry flying minute
  + Give every flying minute
  - Fadeth to shine no more;
  + Fadeth to shine no more;
  - Work, while the night is dark'ning,
  + Work, while the night is darkening,
  ```
  **注意**: `flow'rs` 应转换为 `flowers`，`dark'ning` 应转换为 `darkening`

---

### 368_structured.json

#### 问题1：缩写转换
- **位置**: lyrics 字段
- **数量**: 3 处
- **需要修改的内容**:
  ```diff
  - Thou comest not to be serv'd,
  + Thou comest not to be served,
  - Thou hath willed ev'ry one be saved,
  + Thou hath willed every one be saved,
  - But detest evil and sins,
  + But detest evil and sins,
  ```
  **注意**: `t'ward sinners` 中的 `t'ward` 也是缩写，需要转换

---

### 370_structured.json

#### 问题1：段落编号格式
- **位置**: lyrics 字段
- **数量**: 全部5节
- **需要修改的内容**:
  ```diff
  - 1. A new Jerusalem we seek,
  + 1.\nA new Jerusalem we seek,
  ```
  当前格式为 `1. ` 后直接跟文本，标准格式应为 `1.\n` 后跟文本

#### 问题2：单词拼写
- **位置**: lyrics 字段
- **数量**: 1 处
- **需要修改的内容**:
  ```diff
  - Where swords are changed into plow shares,
  + Where swords are changed into plowshares,
  ```

---

### 373_structured.json

#### 问题1：结尾格式
- **位置**: lyrics 字段
- **数量**: 1 处
- **需要修改的内容**:
  ```diff
  - (A-men)
  + (Amen)
  ```

---

### 374_structured.json

#### 问题1：缩写转换
- **位置**: lyrics 字段
- **数量**: 1 处
- **需要修改的内容**:
  ```diff
  - There let the way appear Steps unto heav'n;
  + There let the way appear Steps unto heaven;
  ```

---

### 376_structured.json

#### 问题1：缩写转换
- **位置**: lyrics 字段
- **数量**: 2 处
- **需要修改的内容**:
  ```diff
  - Will thro' the ages be glory for me.
  + Will through the ages be glory for me.
  ```
  (在每节末尾重复出现)

---

### 377_structured.json

#### 问题1：缩写转换
- **位置**: lyrics 字段
- **数量**: 1 处
- **需要修改的内容**:
  ```diff
  - But when trav'ling days are over,
  + But when travelling days are over,
  ```

---

### 379_structured.json

#### 问题1：缩写转换
- **位置**: lyrics 字段
- **数量**: 2 处
- **需要修改的内容**:
  ```diff
  - Yea, tho' I walk thro' the valley of the shadow of death,
  + Yea, though I walk through the valley of the shadow of death,
  ```

---

### 381_structured.json

#### 备注：语法错误
- **位置**: lyrics 字段第2节
- **问题**: `As the heaven are high above the earth` 应为 `As the heavens are high above the earth`
- **建议**: 人工校对时确认并修正

---

### 382_structured.json

#### 问题1：行内换行空格
- **位置**: lyrics 字段
- **数量**: 3 处
- **需要修改的内容**:
  ```diff
  - The Lord shall preserve thee \nfrom all evil:
  + The Lord shall preserve thee\nfrom all evil:
  - from this time forth \nand for ever more.
  + from this time forth\nand for ever more.
  ```

---

### 384_structured.json

#### 问题1：缩写转换
- **位置**: lyrics 字段
- **数量**: 1 处
- **需要修改的内容**:
  ```diff
  - Praise God in His sanctuary:\nPraise Him in the firmament of His pow'r.
  + Praise God in His sanctuary:\nPraise Him in the firmament of His power.
  ```

---

### 385_structured.json

#### 问题1：缩写转换
- **位置**: lyrics 字段
- **数量**: 5 处
- **需要修改的内容**:
  ```diff
  - All heav'n worships in great awe,
  + All heaven worships in great awe,
  - Thro' all time true sov'reign Son.
  + Through all time true sovereign Son.
  - Tho' into one heart alone may fall your song of cheer,
  + Though into one heart alone may fall your song of cheer,
  ```
  **注意**: `sov'reign` 应转换为 `sovereign`

---

### 386_structured.json

#### 问题1：缩写转换
- **位置**: lyrics 字段
- **数量**: 1 处
- **需要修改的内容**:
  ```diff
  - Hov'ring high Thou judge of all;
  + Hovering high Thou judge of all;
  ```

---

### 387_structured.json

#### 备注：跨行连字符（排版需要）
- **位置**: lyrics 字段
- **示例**:
  - `pre-\npared` → `prepared` (跨行)
  - `de-\nliver` → `deliver` (跨行)
- **说明**: 这些是歌谱排版需要的跨行分割，应保持不变

---

### 388_structured.json

#### 备注：跨行连字符（排版需要）
- **位置**: lyrics 字段
- **示例**:
  - `magni-\nfy` → `magnify`
  - `re-\njoiced` → `rejoiced`
  - `gener-\nations` → `generations`
  - `imagi-\nnation` → `imagination`
- **说明**: 这些是歌谱排版需要的跨行分割，应保持不变

---

### 389_structured.json

#### 问题1：行内换行空格
- **位置**: lyrics 字段
- **数量**: 2 处
- **需要修改的内容**:
  ```diff
  - Lord, have mercy upon us, \nand incline our hearts to keep this law.
  + Lord, have mercy upon us,\nand incline our hearts to keep this law.
  - Lord, have mercy upon us, \nand write all these Thy laws in our \nhearts, we beseech Thee.
  + Lord, have mercy upon us,\nand write all these Thy laws in our\nhearts, we beseech Thee.
  ```

---

### 391_structured.json

#### 问题1：缩写转换
- **位置**: lyrics 字段
- **数量**: 1 处
- **需要修改的内容**:
  ```diff
  - Heav'n and earth are full of Thy glory,
  + Heaven and earth are full of Thy glory,
  ```

---

### 394_structured.json

#### 问题1：行内换行空格
- **位置**: lyrics 字段
- **数量**: 3 处
- **需要修改的内容**:
  ```diff
  - Thy kingdom come, Thy will be done on \nearth as it is in heaven.
  + Thy kingdom come, Thy will be done on\nearth as it is in heaven.
  - And lead us not into temptation, but de-\nliver us from evil.
  + And lead us not into temptation, but de-\nliver us from evil.
  - For Thine is the kingdom, and the power, and the glory for \never. Amen.
  + For Thine is the kingdom, and the power, and the glory for\never. Amen.
  ```
  **注意**: `de-\nliver` 是跨行连字符，应保持不变

---

## 修改汇总

| 问题类型 | 文件数 | 总处数 |
|----------|--------|--------|
| 行内换行空格 | 7 | 19 |
| 缩写转换 | 16 | 35 |
| meter_name 大小写 | 0 | 0 |
| 段落编号格式 | 1 | 5 |
| **合计** | **24** | **59** |

## 需要特殊注意的文件

如有需要人工确认的复杂情况，在此列出：

1. **358_structured.json**: 包含拼写错误 (`My we` 应为 `May we`，`Waling` 应为 `Walking`)，这是内容问题而非格式问题

2. **370_structured.json**: 段落编号格式不标准，使用 `1. ` 而非 `1.\n`，需要调整

3. **381_structured.json**: 语法错误 (`heaven are` 应为 `heavens are`)

4. **387_structured.json**: 大量跨行连字符用于排版对齐，这些应该保持不变

5. **388_structured.json**: 大量跨行连字符 (`magni-\nfy` 等)，这些是歌谱排版需求

6. **394_structured.json**: 混合了跨行连字符 (`de-\nliver`) 和行尾空格问题，需要区分处理

## 建议

1. **缩写转换优先级**: 建议优先处理常见的缩写如 `heav'n`, `ev'ry`, `thro'` 等，这些是明确的格式问题

2. **跨行连字符处理**: 对于跨行连字符（如 `de-\nliver`），建议保持不变，因为这是歌谱排版的实际需求

3. **内容问题标注**: 对于 358, 381 等文件中的拼写/语法错误，虽然不属于格式规范范围，但建议在人工校对时一并修正

4. **段落编号统一**: 370 号文件的段落编号格式需要与其他文件统一

5. **特殊情况保留**: `t'ward` 这种形式在某些文件中可能是古体诗歌的用法，建议保留或由人工确认

6. **结尾格式统一**: 373 号文件的 `(A-men)` 应统一为 `(Amen)`

7. **副歌格式一致性**: 检查所有文件的副歌标记是否统一使用 `[Refrain]` 格式（本批次看起来已经统一）
