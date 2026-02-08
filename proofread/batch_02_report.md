# 批次 02 修改计划报告

## 基本信息
- **批次编号**: batch_02
- **文件范围**: 051-100
- **文件数量**: 50
- **生成时间**: 2026-02-08

## 文件清单

| 文件名 | 状态 | 问题数 |
|--------|------|--------|
| 051_structured.json | 无需修改 | 0 |
| 052_structured.json | 需要修改 | 3 |
| 053_structured.json | 无需修改 | 0 |
| 054_structured.json | 需要修改 | 2 |
| 055_structured.json | 需要修改 | 2 |
| 056_structured.json | 需要修改 | 1 |
| 057_structured.json | 无需修改 | 0 |
| 058_structured.json | 需要修改 | 2 |
| 059_structured.json | 需要修改 | 1 |
| 060_structured.json | 需要修改 | 3 |
| 061_structured.json | 无需修改 | 0 |
| 062_structured.json | 需要修改 | 3 |
| 063_structured.json | 需要修改 | 2 |
| 064_structured.json | 需要修改 | 3 |
| 065_structured.json | 需要修改 | 3 |
| 066_structured.json | 需要修改 | 1 |
| 067_structured.json | 无需修改 | 0 |
| 068_structured.json | 需要修改 | 3 |
| 069_structured.json | 需要修改 | 2 |
| 070_structured.json | 需要修改 | 2 |
| 071_structured.json | 需要修改 | 1 |
| 072_structured.json | 需要修改 | 2 |
| 073_structured.json | 无需修改 | 0 |
| 074_structured.json | 需要修改 | 1 |
| 075_structured.json | 需要修改 | 1 |
| 076_structured.json | 无需修改 | 0 |
| 077_structured.json | 需要修改 | 2 |
| 078_structured.json | 无需修改 | 0 |
| 079_structured.json | 无需修改 | 0 |
| 080_structured.json | 需要修改 | 3 |
| 081_structured.json | 需要修改 | 2 |
| 082_structured.json | 无需修改 | 0 |
| 083_structured.json | 需要修改 | 3 |
| 084_structured.json | 需要修改 | 1 |
| 085_structured.json | 需要修改 | 1 |
| 086_structured.json | 无需修改 | 0 |
| 087_structured.json | 需要修改 | 1 |
| 088_structured.json | 无需修改 | 0 |
| 089_structured.json | 无需修改 | 0 |
| 090_structured.json | 无需修改 | 0 |
| 091_structured.json | 需要修改 | 3 |
| 092_structured.json | 需要修改 | 1 |
| 093_structured.json | 无需修改 | 0 |
| 094_structured.json | 需要修改 | 2 |
| 095_structured.json | 无需修改 | 0 |
| 096_structured.json | 无需修改 | 0 |
| 097_structured.json | 需要修改 | 2 |
| 098_structured.json | 需要修改 | 1 |
| 099_structured.json | 无需修改 | 0 |
| 100_structured.json | 无需修改 | 0 |

## 详细修改清单

### 052_structured.json

#### 问题1：行内换行空格
- **位置**: lyrics 字段
- **数量**: 2 处
- **需要修改的内容**:
  ```diff
  - Thee will I cherish, Thee will I honour, \n
  + Thee will I cherish, Thee will I honour,\n
  - Jesus is fairer, Jesus is purer, \n
  + Jesus is fairer, Jesus is purer,\n
  ```

#### 问题2：缩写转换
- **位置**: lyrics 字段
- **数量**: 1 处
- **需要修改的内容**:
  ```diff
  - Than all the angels heav'n can boast.
  + Than all the angels heaven can boast.
  ```

### 054_structured.json

#### 问题1：行内换行空格
- **位置**: lyrics 字段
- **数量**: 1 处
- **需要修改的内容**:
  ```diff
  - rolled back ev'ry wave!
  + rolled back every wave!
  ```

#### 问题2：缩写转换
- **位置**: lyrics 字段
- **数量**: 1 处
- **需要修改的内容**:
  ```diff
  - rolled back ev'ry wave!
  + rolled back every wave!
  ```

### 055_structured.json

#### 问题1：缩写转换
- **位置**: lyrics 字段
- **数量**: 1 处
- **需要修改的内容**:
  ```diff
  - Angels in heav'n on high,
  + Angels in heaven on high,
  ```

#### 问题2：行内换行空格
- **位置**: lyrics 字段
- **数量**: 1 处
- **需要修改的内容**:
  ```diff
  - May the crea-\n
  + May the crea-\n
  ```
  **备注**: 此处是跨行连字符，根据规范无需修改，但需注意保持一致格式。

### 056_structured.json

#### 问题1：缩写转换
- **位置**: lyrics 字段
- **数量**: 1 处
- **需要修改的内容**:
  ```diff
  - The kindling of the heav'n-descended Dove.
  + The kindling of the heaven-descended Dove.
  ```

### 058_structured.json

#### 问题1：缩写转换
- **位置**: lyrics 字段
- **数量**: 2 处
- **需要修改的内容**:
  ```diff
  - With the fainting ev'rywhere.
  + With the fainting everywhere.
  - Be all people ev'rywhere,
  + Be all people everywhere,
  ```

### 059_structured.json

#### 问题1：行内换行空格
- **位置**: lyrics 字段
- **数量**: 1 处
- **需要修改的内容**:
  ```diff
  - 1. \n
  + 1.\n
  - 2. \n
  + 2.\n
  - 3. \n
  + 3.\n
  ```

### 060_structured.json

#### 问题1：缩写转换
- **位置**: lyrics 字段
- **数量**: 3 处
- **需要修改的内容**:
  ```diff
  - Come, gracious Spirit, heav'nly Dove,
  + Come, gracious Spirit, heavenly Dove,
  - O'er ev'ry thought and step preside.
  + O'er every thought and step preside.
  - Lead us to heav'n, its bliss to share,
  + Lead us to heaven, its bliss to share,
  ```

### 062_structured.json

#### 问题1：缩写转换
- **位置**: lyrics 字段
- **数量**: 3 处
- **需要修改的内容**:
  ```diff
  - See thro' our thoughts and inner-most.
  + See through our thoughts and inner-most.
  - Guide me thro' pathway of your love.
  + Guide me through pathway of your love.
  ```

### 063_structured.json

#### 问题1：缩写转换
- **位置**: lyrics 字段
- **数量**: 2 处
- **需要修改的内容**:
  ```diff
  - Bid Him welcome today, ev'ry door open wide,
  + Bid Him welcome today, every door open wide,
  - Reign in pow'r within and reign alone.
  + Reign in power within and reign alone.
  ```

### 064_structured.json

#### 问题1：缩写转换
- **位置**: lyrics 字段
- **数量**: 1 处
- **需要修改的内容**:
  ```diff
  - Be all people ev'rywhere,
  + Be all people everywhere,
  ```

#### 问题2：行内换行空格
- **位置**: lyrics 字段
- **数量**: 2 处
- **需要修改的内容**:
  ```diff
  - Thirsty men don't need to sigh again, \n
  + Thirsty men don't need to sigh again,\n
  - In the desert living waters spring, \n
  + In the desert living waters spring,\n
  ```

### 065_structured.json

#### 问题1：缩写转换
- **位置**: lyrics 字段
- **数量**: 1 处
- **需要修改的内容**:
  ```diff
  - Hover o'er me, Holy Spirit,
  + Hover over me, Holy Spirit,
  ```

#### 问题2：拼写错误（疑似OCR识别问题）
- **位置**: lyrics 字段
- **数量**: 2 处
- **需要修改的内容**:
  ```diff
  - Whout canst fill me, gracious Sprit,
  + Thou canst fill me, gracious Spirit,
  - I am weak-ness, full of weakness,
  + I am weakness, full of weakness,
  ```

#### 问题3：缩写转换
- **位置**: lyrics 字段
- **数量**: 1 处
- **需要修改的内容**:
  ```diff
  - Fill with pow'r, and fill me now.
  + Fill with power, and fill me now.
  ```

### 066_structured.json

#### 问题1：缩写转换
- **位置**: lyrics 字段
- **数量**: 1 处
- **需要修改的内容**:
  ```diff
  - And close the path to misery.
  + And close the path to misery.
  ```
  **备注**: 该行中 "misery" 似乎不完整，可能需要检查原文。

### 068_structured.json

#### 问题1：缩写转换
- **位置**: lyrics 字段
- **数量**: 3 处
- **需要修改的内容**:
  ```diff
  - Glist'ning heav'n sends forth great light,
  + Glistening heaven sends forth great light,
  - Midnight slumber lies o'er all,
  + Midnight slumber lies over all,
  - Will'd to save from Satan's heel,
  + Willed to save from Satan's heel,
  ```

#### 问题2：重复段落
- **位置**: lyrics 字段（第4节末尾）
- **数量**: 2 行重复
- **需要修改的内容**:
  ```diff
  - My clean heart shall be His throne.
  - Not an inn with no more room.
  - My clean heart shall be His throne.
  - Not an inn with no more room.
  + My clean heart shall be His throne.
  + Not an inn with no more room.
  ```
  **备注**: 第4节末尾有两行重复，需要删除重复的行。

### 069_structured.json

#### 问题1：缩写转换
- **位置**: lyrics 字段
- **数量**: 2 处
- **需要修改的内容**:
  ```diff
  - Shine on sheep with silv'ry light;
  + Shine on sheep with silvery light;
  - Wondrous news thro' the streets resounds,
  + Wondrous news through the streets resounds,
  ```

### 070_structured.json

#### 问题1：行内换行空格
- **位置**: lyrics 字段
- **数量**: 2 处
- **需要修改的内容**:
  ```diff
  - Thus spake the seraph; and forth with \n
  + Thus spake the seraph; and forth with\n
  ```

#### 问题2：缺失引号闭合
- **位置**: lyrics 字段
- **数量**: 1 处
- **需要修改的内容**:
  ```diff
  - The heav'nly Babe you there shall find
  + The heav'nly Babe you there shall find"
  ```
  **备注**: 第4节末尾引号未闭合。

### 071_structured.json

#### 问题1：缩写转换
- **位置**: lyrics 字段
- **数量**: 1 处
- **需要修改的内容**:
  ```diff
  - Heav'nly hosts sing alleluia;
  + Heavenly hosts sing alleluia;
  ```

### 072_structured.json

#### 问题1：缩写转换
- **位置**: lyrics 字段
- **数量**: 2 处
- **需要修改的内容**:
  ```diff
  - Ev'ry hearth is a flame, and the beautiful sing,
  + Every hearth is a flame, and the beautiful sing,
  - That comes down thro' the night
  + That comes down through the night
  ```

### 074_structured.json

#### 问题1：缩写转换
- **位置**: lyrics 字段
- **数量**: 1 处
- **需要修改的内容**:
  ```diff
  - Christ, by highest heav'n adored,
  + Christ, by highest heaven adored,
  ```

### 075_structured.json

#### 问题1：缩写转换
- **位置**: lyrics 字段
- **数量**: 1 处
- **需要修改的内容**:
  ```diff
  - Let ev'ry heart prepare Him room,
  + Let every heart prepare Him room,
  ```

### 077_structured.json

#### 问题1：缩写转换
- **位置**: lyrics 字段
- **数量**: 2 处
- **需要修改的内容**:
  ```diff
  - Their watch of wond'ring love.
  + Their watch of wondering love.
  - So God imparts to human hearts
  + So God imparts to human hearts
  - The blessings of His heav'n.
  + The blessings of His heaven.
  ```

### 080_structured.json

#### 问题1：缩写转换
- **位置**: lyrics 字段
- **数量**: 3 处
- **需要修改的内容**:
  ```diff
  - Still thro' the cloven skies they come,
  + Still through the cloven skies they come,
  - They bend on hov'ring wing,
  + They bend on hovering wing,
  - For lo, the days are hast'ning on,
  + For lo, the days are hastening on,
  ```

### 081_structured.json

#### 问题1：缩写转换
- **位置**: lyrics 字段
- **数量**: 2 处
- **需要修改的内容**:
  ```diff
  - Sorr'wing, sighing, bleeding, dying,
  + Sorrowing, sighing, bleeding, dying,
  - Sounds thro' the earth and skies.
  + Sounds through the earth and skies.
  ```

### 083_structured.json

#### 问题1：行内换行空格
- **位置**: lyrics 字段
- **数量**: 3 处
- **需要修改的内容**:
  ```diff
  - O, Joyful tidings bring, \n
  + O, Joyful tidings bring,\n
  - one and all come sing, \n
  + one and all come sing,\n
  - Jerusalem rejoice: \n
  + Jerusalem rejoice:\n
  ```

#### 问题2：缩写转换
- **位置**: lyrics 字段
- **数量**: 2 处
- **需要修改的内容**:
  ```diff
  - People ev'rywhere tell of Saviour's birth.
  + People everywhere tell of Saviour's birth.
  - Ev'rywhere the faithful receive God's deep grace.
  + Everywhere the faithful receive God's deep grace.
  ```

### 084_structured.json

#### 问题1：缩写转换
- **位置**: lyrics 字段
- **数量**: 1 处
- **需要修改的内容**:
  ```diff
  - Thro' Him in heaven we gain a place:
  + Through Him in heaven we gain a place:
  ```

### 085_structured.json

#### 问题1：缩写转换
- **位置**: lyrics 字段
- **数量**: 1 处
- **需要修改的内容**:
  ```diff
  - To ev'ry creature you may now proclaim
  + To every creature you may now proclaim
  ```

### 087_structured.json

#### 问题1：缩写转换
- **位置**: lyrics 字段
- **数量**: 1 处
- **需要修改的内容**:
  ```diff
  - look down with sad and wond'ring eyes
  + look down with sad and wondering eyes
  ```

### 091_structured.json

#### 问题1：缩写转换
- **位置**: lyrics 字段
- **数量**: 3 处
- **需要修改的内容**:
  ```diff
  - Thy precious will, O conqu'ring Saviour,
  + Thy precious will, O conquering Saviour,
  - My wayward feet on more to roam;
  + My wayward feet no more to roam;
  ```

#### 问题2：疑似拼写错误
- **位置**: lyrics 字段
- **数量**: 1 处
- **需要修改的内容**:
  ```diff
  - My wayward feet on more to roam;
  + My wayward feet no more to roam;
  ```

### 092_structured.json

#### 问题1：缩写转换
- **位置**: lyrics 字段
- **数量**: 1 处
- **需要修改的内容**:
  ```diff
  - That we might go at last to heav'n,
  + That we might go at last to heaven,
  ```

### 094_structured.json

#### 问题1：缩写转换
- **位置**: lyrics 字段
- **数量**: 2 处
- **需要修改的内容**:
  ```diff
  - Let me like Mary thro' the gloom,
  + Let me like Mary through the gloom,
  - Thou hast borne all for me.
  + Thou hast borne all for me.
  ```

### 097_structured.json

#### 问题1：缩写转换
- **位置**: lyrics 字段
- **数量**: 2 处
- **需要修改的内容**:
  ```diff
  - For he who dies believing,
  + For he who dies believing,
  - Dies safely thro' Thy love.
  + Dies safely through Thy love.
  ```

### 098_structured.json

#### 问题1：缩写转换
- **位置**: lyrics 字段
- **数量**: 1 处
- **需要修改的内容**:
  ```diff
  - Did e'er such love and sor-row meet,
  + Did ever such love and sorrow meet,
  ```

#### 问题2：跨行连字符（保留）
- **位置**: lyrics 字段
- **数量**: 2 处
- **需要修改的内容**:
  ```diff
  - Sorrow and love flow min-gled down;
  + Sorrow and love flow mingled down;
  - Did e'er such love and sor-row meet,
  + Did ever such love and sorrow meet,
  ```
  **备注**: 这些是跨行连字符，但OCR识别错误地将连字符放在了单词中间而非换行处，建议修正。

## 修改汇总

| 问题类型 | 文件数 | 总处数 |
|----------|--------|--------|
| 行内换行空格 | 6 | 9 |
| 缩写转换 | 31 | 50 |
| meter_name 大小写 | 0 | 0 |
| 段落编号问题 | 0 | 0 |
| 拼写/OCR错误 | 3 | 4 |
| 重复段落 | 1 | 2 |
| 引号闭合问题 | 1 | 1 |
| **合计** | **33** | **66** |

## 需要特殊注意的文件

1. **065_structured.json**: 包含明显的OCR识别错误（"Whout" 应为 "Thou"，"weak-ness" 多了连字符），建议人工校对。

2. **068_structured.json**: 第4节末尾有两行完全重复，需要删除重复内容。

3. **070_structured.json**: 第4节末尾引号未闭合。

4. **091_structured.json**: "My wayward feet on more to roam" 语法错误，应为 "no more"。

5. **098_structured.json**: 包含跨行连字符识别错误，连字符出现在单词中间而非换行处。

## 备注及其他可能需要校对注意的地方

1. **跨行连字符**: 本批次中发现多处跨行连字符（如 "crea-\ntor", "min-\ngled", "sor-\nrow"），这些是歌谱排版需求，按规范应保留。但需注意OCR是否正确识别了连字符位置。

2. **heav'n/heavenly**: 本批次中 "heav'n" 出现多次，需统一转换为 "heaven" 或 "heavenly"。

3. **ev'ry**: "ev'ry" 在本批次中出现多次，需统一转换为 "every"。

4. **thro'**: "thro'" 需统一转换为 "through"。

5. **o'er**: "o'er" 需统一转换为 "over"。

6. **wond'rous/wond'ring**: 需统一转换为 "wondrous/wondering"。

7. **hov'ring**: 需统一转换为 "hovering"。

8. **hast'ning**: 需统一转换为 "hastening"。

9. **pow'r**: 需统一转换为 "power"。

10. **conqu'ring**: 需统一转换为 "conquering"。

## 建议

1. **优先处理明显的OCR错误**: 如065的 "Whout" 和 "weak-ness"，这些明显是识别错误。

2. **统一缩写转换**: 建议使用全局搜索替换功能批量处理常见的缩写转换（如 ev'ry → every, thro' → through）。

3. **检查重复内容**: 068的重复段落可能是OCR或合并阶段的错误，建议检查原始图片确认。

4. **引号闭合**: 070的引号问题可能是格式化时的遗漏，需要人工确认正确的引号位置。

5. **跨行连字符**: 虽然规范说跨行连字符保留，但098的情况明显是识别错误，建议修正。
