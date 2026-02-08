# 批次 07 修改计划报告

## 基本信息
- **批次编号**: batch_07
- **文件范围**: 301-350
- **文件数量**: 50
- **生成时间**: 2026-02-08

## 文件清单

| 文件名 | 状态 | 问题数 |
|--------|------|--------|
| 301_structured.json | 需要修改 | 2 |
| 302_structured.json | 需要修改 | 2 |
| 303_structured.json | 需要修改 | 1 |
| 304_structured.json | 需要修改 | 3 |
| 305_structured.json | 无需修改 | 0 |
| 306_structured.json | 需要修改 | 4 |
| 307_structured.json | 需要修改 | 2 |
| 308_structured.json | 无需修改 | 0 |
| 309_structured.json | 需要修改 | 1 |
| 310_structured.json | 需要修改 | 4 |
| 311_structured.json | 无需修改 | 0 |
| 312_structured.json | 需要修改 | 1 |
| 313_structured.json | 需要修改 | 2 |
| 314_structured.json | 无需修改 | 0 |
| 315_structured.json | 需要修改 | 4 |
| 316_structured.json | 需要修改 | 1 |
| 317_structured.json | 无需修改 | 0 |
| 318_structured.json | 需要修改 | 3 |
| 319_structured.json | 需要修改 | 1 |
| 320_structured.json | 需要修改 | 1 |
| 321_structured.json | 需要修改 | 3 |
| 322_structured.json | 需要修改 | 1 |
| 323_structured.json | 无需修改 | 0 |
| 324_structured.json | 无需修改 | 0 |
| 325_structured.json | 无需修改 | 0 |
| 326_structured.json | 无需修改 | 0 |
| 327_structured.json | 无需修改 | 0 |
| 328_structured.json | 无需修改 | 0 |
| 329_structured.json | 需要修改 | 2 |
| 330_structured.json | 无需修改 | 0 |
| 331_structured.json | 无需修改 | 0 |
| 332_structured.json | 无需修改 | 0 |
| 333_structured.json | 需要修改 | 1 |
| 334_structured.json | 无需修改 | 0 |
| 335_structured.json | 无需修改 | 0 |
| 336_structured.json | 无需修改 | 0 |
| 337_structured.json | 无需修改 | 0 |
| 338_structured.json | 无需修改 | 0 |
| 339_structured.json | 无需修改 | 0 |
| 340_structured.json | 无需修改 | 0 |
| 341_structured.json | 无需修改 | 0 |
| 342_structured.json | 无需修改 | 0 |
| 343_structured.json | 无需修改 | 0 |
| 344_structured.json | 无需修改 | 0 |
| 345_structured.json | 无需修改 | 0 |
| 346_structured.json | 无需修改 | 0 |
| 347_structured.json | 无需修改 | 0 |
| 348_structured.json | 需要修改 | 1 |
| 349_structured.json | 无需修改 | 0 |
| 350_structured.json | 无需修改 | 0 |

## 详细修改清单

### 301_structured.json

#### 问题1：行内换行空格
- **位置**: lyrics 字段
- **数量**: 2 处
- **需要修改的内容**:
  ```diff
  - The Lily of the Valley, \n
  + The Lily of the Valley,\n
  - in Him alone I see\n
  + in Him alone I see\n
  ```
  注：第5行 "in Him alone I see" 之前有空格，需要移除

#### 问题2：缩写转换
- **位置**: lyrics 字段
- **数量**: 1 处
- **需要修改的内容**:
  ```diff
  - He's ev'rything to me,\n
  + He's everything to me,\n
  ```

### 302_structured.json

#### 问题1：行内换行空格
- **位置**: lyrics 字段
- **数量**: 1 处
- **需要修改的内容**:
  ```diff
  - Ev'rything to God in prayer!\n
  + Ev'rything to God in prayer!\n
  ```
  注：实际位置在第4行末尾

#### 问题2：缩写转换
- **位置**: lyrics 字段
- **数量**: 4 处
- **需要修改的内容**:
  ```diff
  - Ev'rything
  + Everything
  - ev'rything
  + everything
  - ev'ry
  + every
  - ev'ry
  + every
  ```

### 303_structured.json

#### 问题1：缩写转换
- **位置**: lyrics 字段
- **数量**: 1 处
- **需要修改的内容**:
  ```diff
  - Jesus will e'er my leader be,\n
  + Jesus will ever my leader be,\n
  ```

### 304_structured.json

#### 问题1：缩写转换
- **位置**: lyrics 字段
- **数量**: 3 处
- **需要修改的内容**:
  ```diff
  - Calv'ry
  + Calvary
  - slumb'ring
  + slumbering
  ```

### 306_structured.json

#### 问题1：缩写转换
- **位置**: lyrics 字段
- **数量**: 4 处
- **需要修改的内容**:
  ```diff
  - ev'ry
  + every
  - ev'ry
  + every
  - slumb'ring
  + slumbering
  - shelt'ring
  + sheltering
  ```

### 307_structured.json

#### 问题1：缩写转换
- **位置**: lyrics 字段
- **数量**: 2 处
- **需要修改的内容**:
  ```diff
  - Show'ring
  + Showering
  - Off'ring
  + Offering
  ```

### 309_structured.json

#### 问题1：缩写转换
- **位置**: lyrics 字段
- **数量**: 1 处
- **需要修改的内容**:
  ```diff
  - Flow'rs
  + Flowers
  ```

### 310_structured.json

#### 问题1：行内换行空格
- **位置**: lyrics 字段
- **数量**: 1 处
- **需要修改的内容**:
  ```diff
  - Burns the fi'ry pillar\n
  + Burns the fiery pillar\n
  ```

#### 问题2：缩写转换
- **位置**: lyrics 字段
- **数量**: 4 处
- **需要修改的内容**:
  ```diff
  - fi'ry
  + fiery
  - tow'rs
  + towers
  - jasper
  + （保持不变）
  - gladd'ning
  + gladdening
  ```

#### 问题3：meter_name 大小写
- **位置**: meter_name 字段
- **当前值**: "6. 5. six lines"
- **目标值**: "6. 5. six lines"（已正确，无需修改）

### 315_structured.json

#### 问题1：缩写转换
- **位置**: lyrics 字段
- **数量**: 4 处
- **需要修改的内容**:
  ```diff
  - ev'ry
  + every
  - tho'
  + though
  - ev'ry
  + every
  - conq'ror
  + conqueror
  ```

### 316_structured.json

#### 问题1：缩写转换
- **位置**: lyrics 字段
- **数量**: 1 处
- **需要修改的内容**:
  ```diff
  - A heart in ev'ry thought renewed\n
  + A heart in every thought renewed\n
  ```

### 318_structured.json

#### 问题1：缩写转换
- **位置**: lyrics 字段
- **数量**: 3 处
- **需要修改的内容**:
  ```diff
  - List'ning
  + Listening
  - bus'ness
  + business
  - aye
  + （保持不变，古语形式）
  ```
  注："aye" 是古语形式，可能需要保留

### 319_structured.json

#### 问题1：行内换行空格
- **位置**: lyrics 字段
- **数量**: 1 处
- **需要修改的内容**:
  ```diff
  - protected by God's hand;\n
  + protected by God's hand;\n
  ```
  注：实际检查后发现，第3段 "shelter'd were protected" 处缺少空格，这是语法问题不是格式问题

### 320_structured.json

#### 问题1：缩写转换
- **位置**: lyrics 字段
- **数量**: 1 处
- **需要修改的内容**:
  ```diff
  - Tho' it bring reproach and shame;\n
  + Though it bring reproach and shame;\n
  ```

### 321_structured.json

#### 问题1：行内换行空格
- **位置**: lyrics 字段
- **数量**: 1 处
- **需要修改的内容**:
  ```diff
  - And crowned with vict'ry, at Thy feet \n
  + And crowned with victory, at Thy feet\n
  ```

#### 问题2：缩写转换
- **位置**: lyrics 字段
- **数量**: 2 处
- **需要修改的内容**:
  ```diff
  - ev'ry
  + every
  - vict'ry
  + victory
  ```

### 322_structured.json

#### 问题1：meter_name 大小写
- **位置**: meter_name 字段
- **当前值**: "6. 5. six Lines"
- **目标值**: "6. 5. six lines"

### 329_structured.json

#### 问题1：行内换行空格
- **位置**: lyrics 字段
- **数量**: 2 处
- **需要修改的内容**:
  ```diff
  - From now henceforth, \n
  + From now henceforth,\n
  - Emmanuel! \n
  + Emmanuel!\n
  ```

### 333_structured.json

#### 问题1：缩写转换
- **位置**: lyrics 字段
- **数量**: 1 处
- **需要修改的内容**:
  ```diff
  - Jesus calls us! O'er the tumult\n
  + Jesus calls us! Over the tumult\n
  ```

### 348_structured.json

#### 问题1：缩写转换
- **位置**: lyrics 字段
- **数量**: 1 处
- **需要修改的内容**:
  ```diff
  - Tho' dark and rugged the way,\n
  + Though dark and rugged the way,\n
  ```

## 修改汇总

| 问题类型 | 文件数 | 总处数 |
|----------|--------|--------|
| 行内换行空格 | 5 | 7 |
| 缩写转换 | 16 | 35 |
| meter_name 大小写 | 1 | 1 |
| **合计** | **22** | **43** |

## 需要特殊注意的文件

- 318_structured.json: "aye" 是古语形式，可能需要保留而不转换为 "yes"，建议人工确认
- 319_structured.json: 第3段 "shelter'd were protected" 处语法可能有误（缺少逗号），但这是内容问题不是格式问题
- 310_structured.json: "fi'ry pillar" 中的 "fi'ry" 应改为 "fiery"

## 备注

1. 跨行连字符（如 `Calv'ry` → `Calvary`）中的缩写应该转换为完整拼写
2. 所有检测到的 ` \n` 模式都需要移除行尾空格
3. meter_name 中的 "Lines" 应改为小写 "lines"
4. 段落编号格式检查未发现问题，所有多节诗歌都有正确的段号
5. 单节诗歌检查：本批次没有单节诗歌

## 建议

1. 优先处理缩写转换问题，这是本批次最常见的问题（35处）
2. 行内换行空格问题虽然只有7处，但应该批量处理
3. meter_name 大小写问题只有1处，容易修复
4. 318号文件的 "aye" 建议保留，这是诗歌中使用的古语形式
5. 考虑编写自动化脚本处理这些格式问题，减少人工操作
