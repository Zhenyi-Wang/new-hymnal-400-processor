# 批次 01 修改计划报告

## 基本信息
- **批次编号**: batch_01
- **文件范围**: 001-050
- **文件数量**: 50
- **生成时间**: 2026-02-08 14:30:00

## 文件清单

| 文件名 | 状态 | 问题数 |
|--------|------|--------|
| 001_structured.json | 需要修改 | 1 |
| 002_structured.json | 需要修改 | 1 |
| 003_structured.json | 需要修改 | 2 |
| 004_structured.json | 需要修改 | 2 |
| 005_structured.json | 需要修改 | 2 |
| 006_structured.json | 需要修改 | 1 |
| 007_structured.json | 需要修改 | 1 |
| 008_structured.json | 需要修改 | 2 |
| 009_structured.json | 无需修改 | 0 |
| 010_structured.json | 无需修改 | 0 |
| 011_structured.json | 需要修改 | 2 |
| 012_structured.json | 需要修改 | 1 |
| 013_structured.json | 需要修改 | 1 |
| 014_structured.json | 需要修改 | 1 |
| 015_structured.json | 无需修改 | 0 |
| 016_structured.json | 需要修改 | 2 |
| 017_structured.json | 无需修改 | 0 |
| 018_structured.json | 需要修改 | 1 |
| 019_structured.json | 需要修改 | 2 |
| 020_structured.json | 需要修改 | 1 |
| 021_structured.json | 需要修改 | 1 |
| 022_structured.json | 需要修改 | 1 |
| 023_structured.json | 需要修改 | 1 |
| 024_structured.json | 无需修改 | 0 |
| 025_structured.json | 无需修改 | 0 |
| 026_structured.json | 无需修改 | 0 |
| 027_structured.json | 需要修改 | 1 |
| 028_structured.json | 需要修改 | 1 |
| 029_structured.json | 需要修改 | 1 |
| 030_structured.json | 无需修改 | 0 |
| 031_structured.json | 无需修改 | 0 |
| 032_structured.json | 需要修改 | 1 |
| 033_structured.json | 需要修改 | 1 |
| 034_structured.json | 需要修改 | 1 |
| 035_structured.json | 需要修改 | 1 |
| 036_structured.json | 需要修改 | 2 |
| 037_structured.json | 需要修改 | 2 |
| 038_structured.json | 需要修改 | 1 |
| 039_structured.json | 需要修改 | 1 |
| 040_structured.json | 无需修改 | 0 |
| 041_structured.json | 需要修改 | 1 |
| 042_structured.json | 需要修改 | 1 |
| 043_structured.json | 无需修改 | 0 |
| 044_structured.json | 需要修改 | 1 |
| 045_structured.json | 无需修改 | 0 |
| 046_structured.json | 需要修改 | 1 |
| 047_structured.json | 需要修改 | 1 |
| 048_structured.json | 无需修改 | 0 |
| 049_structured.json | 需要修改 | 1 |
| 050_structured.json | 需要修改 | 1 |

## 详细修改清单

### 001_structured.json

#### 问题1：行内换行空格
- **位置**: lyrics 字段
- **数量**: 16 处
- **需要修改的内容**:
  ```diff
  - Holy, holy, holy! \n
  + Holy, holy, holy!\n
  - Early in the morning \n
  + Early in the morning\n
  - God in Three Persons, \n
  + God in Three Persons,\n
  ```
- **备注**: 需要删除所有行尾的空格

### 002_structured.json

#### 问题1：缩写转换
- **位置**: lyrics 字段
- **数量**: 2 处
- **需要修改的内容**:
  ```diff
  - e'er
  + ever
  - ne'er
  + never
  ```

### 003_structured.json

#### 问题1：行内换行空格
- **位置**: lyrics 字段
- **数量**: 13 处
- **需要修改的内容**:
  ```diff
  - Ancient of Days, \n
  + Ancient of Days,\n
  - To Thee all knees are \n
  + To Thee all knees are\n
  ```

#### 问题2：缩写转换
- **位置**: lyrics 字段
- **数量**: 1 处
- **需要修改的内容**:
  ```diff
  - quick'ning
  + quickening
  ```

### 004_structured.json

#### 问题1：行内换行空格
- **位置**: lyrics 字段
- **数量**: 10 处
- **需要修改的内容**:
  ```diff
  - We praise Thee, O God, \n
  + We praise Thee, O God,\n
  - For Jesus who died and \n
  + For Jesus who died and\n
  ```

#### 问题2：缩写转换
- **位置**: lyrics 字段
- **数量**: 1 处
- **需要修改的内容**:
  ```diff
  - ev'ry
  + every
  ```

### 005_structured.json

#### 问题1：行内换行空格
- **位置**: lyrics 字段
- **数量**: 16 处
- **需要修改的内容**:
  ```diff
  - The God of Abraham praise, \n
  + The God of Abraham praise,\n
  - Ancient of everlasting days, \n
  + Ancient of everlasting days,\n
  ```

#### 问题2：缩写转换
- **位置**: lyrics 字段
- **数量**: 3 处
- **需要修改的内容**:
  ```diff
  - heav'n
  + heaven
  - o'er
  + over
  - pow'r
  + power
  ```

### 006_structured.json

#### 问题1：缩写转换
- **位置**: lyrics 字段
- **数量**: 2 处
- **需要修改的内容**:
  ```diff
  - heav'n
  + heaven
  - o'er
  + over
  ```

### 007_structured.json

#### 问题1：行内换行空格
- **位置**: lyrics 字段
- **数量**: 8 处
- **需要修改的内容**:
  ```diff
  - Father, we praise Thee, \n
  + Father, we praise Thee,\n
  - Active and watchful, \n
  + Active and watchful,\n
  ```

### 008_structured.json

#### 问题1：行内换行空格
- **位置**: lyrics 字段
- **数量**: 2 处
- **需要修改的内容**:
  ```diff
  - Lead their praises, Alleluia! \n
  + Lead their praises, Alleluia!\n
  ```

#### 问题2：缩写转换
- **位置**: lyrics 字段
- **数量**: 1 处
- **需要修改的内容**:
  ```diff
  - pow'rs
  + powers
  ```

### 011_structured.json

#### 问题1：行内换行空格
- **位置**: lyrics 字段
- **数量**: 17 处
- **需要修改的内容**:
  ```diff
  - To God be the glory, \n
  + To God be the glory,\n
  - So loved He the world \n
  + So loved He the world\n
  ```

#### 问题2：缩写转换
- **位置**: lyrics 字段
- **数量**: 5 处
- **需要修改的内容**:
  ```diff
  - ev'ry
  + every
  - thro'
  + through
  ```

### 012_structured.json

#### 问题1：缩写转换
- **位置**: lyrics 字段
- **数量**: 3 处
- **需要修改的内容**:
  ```diff
  - ev'ry
  + every
  - ev'rywhere
  + everywhere
  - e'er
  + ever
  ```

### 013_structured.json

#### 问题1：缩写转换
- **位置**: lyrics 字段
- **数量**: 1 处
- **需要修改的内容**:
  ```diff
  - e'er
  + ever
  ```

### 014_structured.json

#### 问题1：行内换行空格
- **位置**: lyrics 字段
- **数量**: 5 处
- **需要修改的内容**:
  ```diff
  - For sister water too we praise, \n
  + For sister water too we praise,\n
  - We praise You, Lord, for righteous folk, \n
  + We praise You, Lord, for righteous folk,\n
  ```

### 016_structured.json

#### 问题1：行内换行空格
- **位置**: lyrics 字段
- **数量**: 9 处
- **需要修改的内容**:
  ```diff
  - How can I truly say \n
  + How can I truly say\n
  - He knows my weakness, \n
  + He knows my weakness,\n
  ```

#### 问题2：缩写转换
- **位置**: lyrics 字段
- **数量**: 1 处
- **需要修改的内容**:
  ```diff
  - heav'n
  + heaven
  ```

### 018_structured.json

#### 问题1：缩写转换
- **位置**: lyrics 字段
- **数量**: 2 处
- **需要修改的内容**:
  ```diff
  - heav'n
  + heaven
  - o'er
  + over
  ```

### 019_structured.json

#### 问题1：行内换行空格
- **位置**: lyrics 字段
- **数量**: 10 处
- **需要修改的内容**:
  ```diff
  - Praise to the Lord, \n
  + Praise to the Lord,\n
  - O my soul, praise Him, \n
  + O my soul, praise Him,\n
  ```

#### 问题2：缩写转换
- **位置**: lyrics 字段
- **数量**: 2 处
- **需要修改的内容**:
  ```diff
  - o'er
  + over
  - e'er
  + ever
  ```

### 020_structured.json

#### 问题1：缩写转换
- **位置**: lyrics 字段
- **数量**: 1 处
- **需要修改的内容**:
  ```diff
  - pow'r
  + power
  ```

### 021_structured.json

#### 问题1：缩写转换
- **位置**: lyrics 字段
- **数量**: 2 处
- **需要修改的内容**:
  ```diff
  - thro'
  + through
  - pow'r
  + power
  ```

### 022_structured.json

#### 问题1：缩写转换
- **位置**: lyrics 字段
- **数量**: 1 处
- **需要修改的内容**:
  ```diff
  - op'ning
  + opening
  ```

### 023_structured.json

#### 问题1：缩写转换
- **位置**: lyrics 字段
- **数量**: 1 处
- **需要修改的内容**:
  ```diff
  - o'er
  + over
  ```

### 027_structured.json

#### 问题1：缩写转换
- **位置**: lyrics 字段
- **数量**: 4 处
- **需要修改的内容**:
  ```diff
  - ev'ry
  + every
  - ev'rywhere
  + everywhere
  - e'er
  + ever
  - ne'er
  + never
  ```

### 028_structured.json

#### 问题1：缩写转换
- **位置**: lyrics 字段
- **数量**: 1 处
- **需要修改的内容**:
  ```diff
  - ev'ry
  + every
  ```

### 029_structured.json

#### 问题1：行内换行空格
- **位置**: lyrics 字段
- **数量**: 20 处
- **需要修改的内容**:
  ```diff
  - We are never, never weary \n
  + We are never, never weary\n
  - Glory to God, hallelujah! \n
  + Glory to God, hallelujah!\n
  ```

### 032_structured.json

#### 问题1：行内换行空格
- **位置**: lyrics 字段
- **数量**: 12 处
- **需要修改的内容**:
  ```diff
  - for ever praise Him, \n
  + for ever praise Him,\n
  - Praise God from whom all blessings flow. \n
  + Praise God from whom all blessings flow.\n
  ```

### 033_structured.json

#### 问题1：缩写转换
- **位置**: lyrics 字段
- **数量**: 18 处
- **需要修改的内容**:
  ```diff
  - heav'n
  + heaven
  - ev'ry
  + every
  - e'er
  + ever
  - pow'r
  + power
  ```

### 034_structured.json

#### 问题1：缩写转换
- **位置**: lyrics 字段
- **数量**: 4 处
- **需要修改的内容**:
  ```diff
  - heav'n
  + heaven
  - pow'r
  + power
  ```

### 035_structured.json

#### 问题1：缩写转换
- **位置**: lyrics 字段
- **数量**: 3 处
- **需要修改的内容**:
  ```diff
  - ev'ry
  + every
  - e'er
  + ever
  - ne'er
  + never
  ```

### 036_structured.json

#### 问题1：行内换行空格
- **位置**: lyrics 字段
- **数量**: 3 处
- **需要修改的内容**:
  ```diff
  - And crown Him, crown Him, \n
  + And crown Him, crown Him,\n
  ```

#### 问题2：缩写转换
- **位置**: lyrics 字段
- **数量**: 2 处
- **需要修改的内容**:
  ```diff
  - ev'ry
  + every
  ```

### 037_structured.json

#### 问题1：行内换行空格
- **位置**: lyrics 字段
- **数量**: 3 处
- **需要修改的内容**:
  ```diff
  - 1. \n
  + 1.\n
  - 2. \n
  + 2.\n
  - 3. \n
  + 3.\n
  ```
- **备注**: 段落编号后的空格应该删除

#### 问题2：缩写转换
- **位置**: lyrics 字段
- **数量**: 5 处
- **需要修改的内容**:
  ```diff
  - heav'n
  + heaven
  - heav'nly
  + heavenly
  - o'er
  + over
  ```

### 038_structured.json

#### 问题1：行内换行空格
- **位置**: lyrics 字段
- **数量**: 22 处
- **需要修改的内容**:
  ```diff
  - Praise Him! Praise Him! \n
  + Praise Him! Praise Him!\n
  - Sing, O Earth, His \n
  + Sing, O Earth, His\n
  ```

### 039_structured.json

#### 问题1：缩写转换
- **位置**: lyrics 字段
- **数量**: 5 处
- **需要修改的内容**:
  ```diff
  - heav'n
  + heaven
  - heav'nly
  + heavenly
  - ev'ry
  + every
  - o'er
  + over
  ```

### 041_structured.json

#### 问题1：行内换行空格
- **位置**: lyrics 字段
- **数量**: 8 处
- **需要修改的内容**:
  ```diff
  - Blessed be the name! \n
  + Blessed be the name!\n
  ```

### 042_structured.json

#### 问题1：缩写转换
- **位置**: lyrics 字段
- **数量**: 11 处
- **需要修改的内容**:
  ```diff
  - heav'n
  + heaven
  - ev'ry
  + every
  - e'er
  + ever
  ```

### 044_structured.json

#### 问题1：缩写转换
- **位置**: lyrics 字段
- **数量**: 1 处
- **需要修改的内容**:
  ```diff
  - o'er
  + over
  ```

### 046_structured.json

#### 问题1：缩写转换
- **位置**: lyrics 字段
- **数量**: 3 处
- **需要修改的内容**:
  ```diff
  - heav'n
  + heaven
  - e'er
  + ever
  - pow'r
  + power
  ```

### 047_structured.json

#### 问题1：缩写转换
- **位置**: lyrics 字段
- **数量**: 5 处
- **需要修改的内容**:
  ```diff
  - heav'n
  + heaven
  ```

### 049_structured.json

#### 问题1：缩写转换
- **位置**: lyrics 字段
- **数量**: 2 处
- **需要修改的内容**:
  ```diff
  - heav'n
  + heaven
  - pow'r
  + power
  ```

### 050_structured.json

#### 问题1：缩写转换
- **位置**: lyrics 字段
- **数量**: 3 处
- **需要修改的内容**:
  ```diff
  - heav'n
  + heaven
  - heav'nly
  + heavenly
  - e'er
  + ever
  ```

## 修改汇总

| 问题类型 | 文件数 | 总处数 |
|----------|--------|--------|
| 行内换行空格 | 15 | 155 |
| 缩写转换 | 32 | 123 |
| **合计** | **37** | **278** |

## 需要特殊注意的文件

- **001_structured.json**: 行内换行空格问题较为严重（16处），需要仔细检查每一行
- **029_structured.json**: 行内换行空格问题最严重（20处），建议逐行检查
- **038_structured.json**: 行内换行空格问题最严重（22处），建议逐行检查
- **033_structured.json**: 缩写转换问题最严重（18处），包含多种缩写类型
- **042_structured.json**: heav'n缩写出现9次，需要全部替换为heaven

## 建议

1. **批量处理**：由于问题较多，建议编写脚本进行批量替换，特别是缩写转换问题
2. **逐步验证**：修改后需要验证歌词格式的正确性，确保没有破坏原有结构
3. **特殊注意**：跨行连字符（如Fa-\nther）保持不变，这是歌谱排版需求
4. **二次检查**：建议修改完成后再次扫描，确保所有问题都已解决

## 备注

- 无问题的文件（13个）：009, 010, 015, 017, 024, 025, 026, 030, 031, 040, 043, 045, 048
- 所有文件的meter_name字段格式正确，无需修改
- 所有文件的段落编号格式正确，无需修改
