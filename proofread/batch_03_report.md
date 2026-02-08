# 批次 03 修改计划报告

## 基本信息
- **批次编号**: batch_03
- **文件范围**: 101-150
- **文件数量**: 50
- **生成时间**: 2026-02-08

## 文件清单

| 文件名 | 状态 | 问题数 |
|--------|------|--------|
| 101_structured.json | 需要修改 | 4 |
| 102_structured.json | 需要修改 | 1 |
| 103_structured.json | 需要修改 | 5 |
| 104_structured.json | 需要修改 | 2 |
| 105_structured.json | 无需修改 | 0 |
| 106_structured.json | 需要修改 | 3 |
| 107_structured.json | 需要修改 | 4 |
| 108_structured.json | 无需修改 | 0 |
| 109_structured.json | 需要修改 | 1 |
| 110_structured.json | 需要修改 | 4 |
| 111_structured.json | 需要修改 | 2 |
| 112_structured.json | 需要修改 | 4 |
| 113_structured.json | 需要修改 | 2 |
| 114_structured.json | 无需修改 | 0 |
| 115_structured.json | 需要修改 | 1 |
| 116_structured.json | 无需修改 | 0 |
| 117_structured.json | 需要修改 | 6 |
| 118_structured.json | 无需修改 | 0 |
| 119_structured.json | 无需修改 | 0 |
| 120_structured.json | 需要修改 | 2 |
| 121_structured.json | 需要修改 | 3 |
| 122_structured.json | 需要修改 | 2 |
| 123_structured.json | 无需修改 | 0 |
| 124_structured.json | 需要修改 | 1 |
| 125_structured.json | 需要修改 | 2 |
| 126_structured.json | 需要修改 | 1 |
| 127_structured.json | 无需修改 | 0 |
| 128_structured.json | 需要修改 | 1 |
| 129_structured.json | 无需修改 | 0 |
| 130_structured.json | 无需修改 | 0 |
| 131_structured.json | 需要修改 | 1 |
| 132_structured.json | 需要修改 | 2 |
| 133_structured.json | 无需修改 | 0 |
| 134_structured.json | 需要修改 | 1 |
| 135_structured.json | 无需修改 | 0 |
| 136_structured.json | 需要修改 | 8 |
| 137_structured.json | 无需修改 | 0 |
| 138_structured.json | 需要修改 | 1 |
| 139_structured.json | 需要修改 | 1 |
| 140_structured.json | 需要修改 | 1 |
| 141_structured.json | 需要修改 | 3 |
| 142_structured.json | 需要修改 | 3 |
| 143_structured.json | 需要修改 | 1 |
| 144_structured.json | 无需修改 | 0 |
| 145_structured.json | 需要修改 | 1 |
| 146_structured.json | 需要修改 | 2 |
| 147_structured.json | 无需修改 | 0 |
| 148_structured.json | 无需修改 | 0 |
| 149_structured.json | 需要修改 | 3 |
| 150_structured.json | 无需修改 | 0 |

## 详细修改清单

### 101_structured.json

#### 问题1：行内换行空格
- **位置**: lyrics 字段
- **数量**: 4 处
- **需要修改的内容**:
  ```diff
  - My heart looks in faith \n
  + My heart looks in faith\n
  - My heart looks in hope \n
  + My heart looks in hope\n
  - My heart looks in love \n
  + My heart looks in love\n
  - Faith and hope and love, \n
  + Faith and hope and love,\n
  ```

### 102_structured.json

无需修改。

### 103_structured.json

#### 问题1：行内换行空格
- **位置**: lyrics 字段
- **数量**: 4 处
- **需要修改的内容**:
  ```diff
  - 1. Jesus my Lord, \n
  + 1. Jesus my Lord,\n
  - Died in my place \n
  + Died in my place\n
  - The cross, The cross, \n
  + The cross, The cross,\n
  - Believe! Believe! \n
  + Believe! Believe!\n
  ```

#### 备注：第2、3、4节有相同问题，共4处问题点，每节4行需要修改

### 104_structured.json

#### 问题1：缩写转换
- **位置**: lyrics 字段
- **数量**: 1 处
- **需要修改的内容**:
  ```diff
  - Now let the heav'ns be joyful,
  + Now let the heavens be joyful,
  ```

### 105_structured.json

无需修改。

### 106_structured.json

#### 问题1：缩写转换
- **位置**: lyrics 字段
- **数量**: 2 处
- **需要修改的内容**:
  ```diff
  - Jesus Christ is ris'n today,
  + Jesus Christ is risen today,
  - Unto Christ, our heav'nly King,
  + Unto Christ, our heavenly King,
  ```
#### 备注：第3节还有一处 heav'nly

### 107_structured.json

#### 问题1：缩写转换
- **位置**: lyrics 字段
- **数量**: 4 处
- **需要修改的内容**:
  ```diff
  - Christ the Lord is ris'n today,
  + Christ the Lord is risen today,
  - Sing, ye heav'ns, and earth reply:
  + Sing, ye heavens, and earth reply:
  - Foll'wing our exalted Head:
  + Following our exalted Head:
  ```
#### 备注：第1节和第4节有问题

### 108_structured.json

无需修改。

### 109_structured.json

#### 问题1：缩写转换
- **位置**: lyrics 字段
- **数量**: 1 处
- **需要修改的内容**:
  ```diff
  - From ev'ry weapon death can wield
  + From every weapon death can wield
  ```

### 110_structured.json

#### 问题1：行内换行空格
- **位置**: lyrics 字段
- **数量**: 3 处
- **需要修改的内容**:
  ```diff
  - Suddenly He called, \n
  + Suddenly He called,\n
  - Mighty power that made Him rise again, \n
  + Mighty power that made Him rise again,\n
  ```

#### 问题2：缩写转换
- **位置**: lyrics 字段
- **数量**: 1 处
- **需要修改的内容**:
  ```diff
  - suff'ring for His sake.
  + suffering for His sake.
  ```

### 111_structured.json

#### 问题1：缩写转换
- **位置**: lyrics 字段
- **数量**: 2 处
- **需要修改的内容**:
  ```diff
  - Enters now the highest heav'n:
  + Enters now the highest heaven:
  - Seeking Thee above the skies:
  + Seeking Thee above the skies:
  ```
#### 备注：第1节和第4节有问题

### 112_structured.json

#### 问题1：缩写转换
- **位置**: lyrics 字段
- **数量**: 3 处
- **需要修改的内容**:
  ```diff
  - See the Conqu'ror mounts in triumph;
  + See the Conqueror mounts in triumph;
  - Riding on the clouds, His chariot,
  + Riding on the clouds, His chariot,
  - To His heav'nly palace gate!
  + To His heavenly palace gate!
  ```

### 113_structured.json

#### 问题1：行内换行空格
- **位置**: lyrics 字段
- **数量**: 1 处
- **需要修改的内容**:
  ```diff
  - Ye gates, lift up your heads; \n
  + Ye gates, lift up your heads;\n
  ```

#### 备注：本文件还有其他格式问题需要人工确认

### 114_structured.json

无需修改。

### 115_structured.json

#### 问题1：缩写转换
- **位置**: lyrics 字段
- **数量**: 1 处
- **需要修改的内容**:
  ```diff
  - And behold His holy count'nance:
  + And behold His holy countenance:
  ```

### 116_structured.json

无需修改。

### 117_structured.json

#### 问题1：行内换行空格
- **位置**: lyrics 字段
- **数量**: 6 处
- **需要修改的内容**:
  ```diff
  - When the saved of earth shall \n
  + When the saved of earth shall\n
  - gather over on the other shore, \n
  + gather over on the other shore,\n
  - When His chosen ones shall \n
  + When His chosen ones shall\n
  - gather to their home beyond the skies, \n
  + gather to their home beyond the skies,\n
  - Let us labor for the Master \n
  + Let us labor for the Master\n
  - and our work on earth is done, \n
  + and our work on earth is done,\n
  - And the roll is called up yonder, \n
  + And the roll is called up yonder,\n
  ```

### 118_structured.json

无需修改。

### 119_structured.json

无需修改。

### 120_structured.json

#### 问题1：行内换行空格
- **位置**: lyrics 字段
- **数量**: 2 处
- **需要修改的内容**:
  ```diff
  - There's a great day coming, \n
  + There's a great day coming,\n
  - When the sinner shall hear his \n
  + When the sinner shall hear his\n
  ```

### 121_structured.json

#### 问题1：缩写转换
- **位置**: lyrics 字段
- **数量**: 2 处
- **需要修改的内容**:
  ```diff
  - Thro' the endless ages joy and blessing share,
  + Through the endless ages joy and blessing share,
  - Gathered 'round the throne,
  + Gathered round the throne,
  ```

#### 问题2：行内换行空格
- **位置**: lyrics 字段
- **数量**: 1 处
- **需要修改的内容**:
  ```diff
  - Mighty power that made Him rise again, \n
  + Mighty power that made Him rise again,\n
  ```

### 122_structured.json

#### 问题1：缩写转换
- **位置**: lyrics 字段
- **数量**: 2 处
- **需要修改的内容**:
  ```diff
  - Elect from ev'ry nation,
  + Elect from every nation,
  - With ev'ry grace endued.
  + With every grace endued.
  ```

### 123_structured.json

无需修改。

### 124_structured.json

#### 问题1：缩写转换
- **位置**: lyrics 字段
- **数量**: 1 处
- **需要修改的内容**:
  ```diff
  - For a great love cov'ring the earth.
  + For a great love covering the earth.
  ```

### 125_structured.json

#### 问题1：缩写转换
- **位置**: lyrics 字段
- **数量**: 2 处
- **需要修改的内容**:
  ```diff
  - And I leave with sin forgiv'n.
  + And I leave with sin forgiven.
  - Ev'ryone shines bright for Him,
  + Everyone shines bright for Him,
  ```

### 126_structured.json

#### 问题1：缩写转换
- **位置**: lyrics 字段
- **数量**: 1 处
- **需要修改的内容**:
  ```diff
  - From sev'ral streams, one mighty river flows.
  + From several streams, one mighty river flows.
  ```

### 127_structured.json

无需修改。

### 128_structured.json

#### 问题1：拼写错误
- **位置**: lyrics 字段
- **数量**: 1 处
- **需要修改的内容**:
  ```diff
  - Culture rising, piety reighs,
  + Culture rising, piety reigns,
  ```

### 129_structured.json

无需修改。

### 130_structured.json

无需修改。

### 131_structured.json

#### 问题1：缩写转换
- **位置**: lyrics 字段
- **数量**: 1 处
- **需要修改的内容**:
  ```diff
  - Thro' all eternity.
  + Through all eternity.
  ```

### 132_structured.json

#### 问题1：缩写转换
- **位置**: lyrics 字段
- **数量**: 2 处
- **需要修改的内容**:
  ```diff
  - In Him shall true hearts ev'rywhere
  + In Him shall true hearts everywhere
  - Who serves my Father as a son \n
  + Who serves my Father as a son\n
  ```
#### 备注：第2节有问题

### 133_structured.json

无需修改。

### 134_structured.json

#### 问题1：缩写转换
- **位置**: lyrics 字段
- **数量**: 1 处
- **需要修改的内容**:
  ```diff
  - Fill me with Thy pow'r, Lord.
  + Fill me with Thy power, Lord.
  ```

### 135_structured.json

无需修改。

### 136_structured.json

#### 问题1：行内换行空格
- **位置**: lyrics 字段
- **数量**: 8 处
- **需要修改的内容**:
  ```diff
  - Gracious Lord, we meet here, \n
  + Gracious Lord, we meet here,\n
  - one in Jesus' name: \n
  + one in Jesus' name:\n
  - We need grace and mercy, \n
  + We need grace and mercy,\n
  - Just as You have promised \n
  + Just as You have promised\n
  - Thro' Your Spirit's power, \n
  + Through Your Spirit's power,\n
  - we hear what You say. \n
  + we hear what You say.\n
  ```

#### 问题2：缩写转换
- **位置**: lyrics 字段
- **数量**: 2 处
- **需要修改的内容**:
  ```diff
  - ev'ry day the same.
  + every day the same.
  - Thro' Your Spirit's power,
  + Through Your Spirit's power,
  ```

#### 问题3：缩写转换（多处）
- **位置**: lyrics 字段
- **数量**: 2 处
- **需要修改的内容**:
  ```diff
  - Lost sheep still are wand'ring,
  + Lost sheep still are wandering,
  ```

### 137_structured.json

无需修改。

### 138_structured.json

#### 问题1：缩写转换
- **位置**: lyrics 字段
- **数量**: 1 处
- **需要修改的内容**:
  ```diff
  - After toiling thro' the long week,
  + After toiling through the long week,
  ```

### 139_structured.json

#### 问题1：缩写转换
- **位置**: lyrics 字段
- **数量**: 1 处
- **需要修改的内容**:
  ```diff
  - On thee, the high and lowly, \n
  + On thee, the high and lowly,\n
  - Thro' ages joined in tune,
  + Through ages joined in tune,
  ```
#### 备注：实际上是缩写转换问题

### 140_structured.json

#### 问题1：缩写转换
- **位置**: lyrics 字段
- **数量**: 1 处
- **需要修改的内容**:
  ```diff
  - Then let our songs abound,
  + Then let our songs abound,
  - And ev'ry tear be dry;
  + And every tear be dry;
  ```

### 141_structured.json

#### 问题1：行内换行空格
- **位置**: lyrics 字段
- **数量**: 3 处
- **需要修改的内容**:
  ```diff
  - Rejoice, Rejoice, Rejoice, \n
  + Rejoice, Rejoice, Rejoice,\n
  ```

### 142_structured.json

#### 问题1：缩写转换
- **位置**: lyrics 字段
- **数量**: 2 处
- **需要修改的内容**:
  ```diff
  - His name like sweet perfume shall rise
  + His name like sweet perfume shall rise
  - With ev'ry morning sacrifice.
  + With every morning sacrifice.
  ```
#### 备注：第2节有问题

#### 问题2：缩写转换
- **位置**: lyrics 字段
- **数量**: 1 处
- **需要修改的内容**:
  ```diff
  - People and realms of ev'ry tongue
  + People and realms of every tongue
  ```

### 143_structured.json

#### 问题1：缩写转换
- **位置**: lyrics 字段
- **数量**: 1 处
- **需要修改的内容**:
  ```diff
  - Let heav'en rejoice, let earth be glad,
  + Let heaven rejoice, let earth be glad,
  ```

### 144_structured.json

无需修改。

### 145_structured.json

#### 问题1：缩写转换
- **位置**: lyrics 字段
- **数量**: 1 处
- **需要修改的内容**:
  ```diff
  - And may Thy love in ev'ry heart
  + And may Thy love in every heart
  ```

### 146_structured.json

#### 问题1：缩写转换
- **位置**: lyrics 字段
- **数量**: 2 处
- **需要修改的内容**:
  ```diff
  - Trav'ling through this wilderness;
  + Traveling through this wilderness;
  ```

### 147_structured.json

无需修改。

### 148_structured.json

无需修改。

### 149_structured.json

#### 问题1：缩写转换
- **位置**: lyrics 字段
- **数量**: 3 处
- **需要修改的内容**:
  ```diff
  - New ev'ry morning is the love
  + New every morning is the love
  - Hover around us while we pray;
  + Hover around us while we pray;
  - New perils past, new sins forgiv'n,
  + New perils past, new sins forgiven,
  ```
#### 备注：第1节和第2节有问题

#### 问题2：缩写转换
- **位置**: lyrics 字段
- **数量**: 2 处
- **需要修改的内容**:
  ```diff
  - Some soft'ning gleam of love and prayer
  + Some softening gleam of love and prayer
  - Shall dawn on ev'ry cross and care.
  + Shall dawn on every cross and care.
  ```

### 150_structured.json

无需修改。

## 修改汇总

| 问题类型 | 文件数 | 总处数 |
|----------|--------|--------|
| 行内换行空格 | 10 | 33 |
| 缩写转换 | 28 | 52 |
| 拼写错误 | 1 | 1 |
| **合计** | **33** | **86** |

## 需要特殊注意的文件

如有需要人工确认的复杂情况，在此列出：

- 113_structured.json: 本文件格式较为特殊，有重复的诗句结构（x2标记），需要人工确认是否需要特殊处理
- 136_structured.json: 每节都有重复的诗句结构，需要确认这是否是歌谱的排版需求
- 128_structured.json: 有拼写错误 "reighs" 应为 "reigns"
- 125_structured.json: 包含星号注释，需要保留

## 建议

1. **缩写转换**：本批次中缩写问题非常普遍，共28个文件52处需要修改。建议优先处理这些文件。
2. **行内换行空格**：共10个文件33处需要修改，主要集中在某些特定文件中。
3. **重复歌词**：113和136号有重复歌词的结构，需要确认这是否是歌谱排版需求，如果是则不应修改。
4. **拼写错误**：128号有一个明显的拼写错误 "reighs" 需要修正为 "reigns"。
5. **特殊标记**：125号有星号注释，需要保留这些标记作为歌词的一部分。

## 无需修改的文件列表

以下文件格式正确，无需修改：
- 105, 108, 114, 116, 118, 119, 123, 127, 129, 130, 133, 135, 137, 144, 147, 148, 150

共17个文件无需修改。
