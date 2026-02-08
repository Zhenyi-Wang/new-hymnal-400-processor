# 批次 06 修改计划报告

## 基本信息
- **批次编号**: batch_06
- **文件范围**: 251-300
- **文件数量**: 50
- **生成时间**: 2026-02-08

## 文件清单

| 文件名 | 状态 | 问题数 |
|--------|------|--------|
| 251_structured.json | 无需修改 | 0 |
| 252_structured.json | 需要修改 | 1 |
| 253_structured.json | 需要修改 | 1 |
| 254_structured.json | 需要修改 | 2 |
| 255_structured.json | 无需修改 | 0 |
| 256_structured.json | 需要修改 | 1 |
| 257_structured.json | 需要修改 | 1 |
| 258_structured.json | 需要修改 | 1 |
| 259_structured.json | 需要修改 | 1 |
| 260_structured.json | 需要修改 | 1 |
| 261_structured.json | 需要修改 | 1 |
| 262_structured.json | 需要修改 | 1 |
| 263_structured.json | 需要修改 | 1 |
| 264_structured.json | 需要修改 | 1 |
| 265_structured.json | 需要修改 | 1 |
| 266_structured.json | 需要修改 | 1 |
| 267_structured.json | 需要修改 | 1 |
| 268_structured.json | 需要修改 | 1 |
| 269_structured.json | 需要修改 | 1 |
| 270_structured.json | 需要修改 | 1 |
| 271_structured.json | 需要修改 | 1 |
| 272_structured.json | 需要修改 | 1 |
| 273_structured.json | 无需修改 | 0 |
| 274_structured.json | 需要修改 | 1 |
| 275_structured.json | 需要修改 | 1 |
| 276_structured.json | 无需修改 | 0 |
| 277_structured.json | 需要修改 | 1 |
| 278_structured.json | 无需修改 | 0 |
| 279_structured.json | 需要修改 | 1 |
| 280_structured.json | 需要修改 | 1 |
| 281_structured.json | 需要修改 | 1 |
| 282_structured.json | 无需修改 | 0 |
| 283_structured.json | 无需修改 | 0 |
| 284_structured.json | 需要修改 | 2 |
| 285_structured.json | 需要修改 | 1 |
| 286_structured.json | 需要修改 | 1 |
| 287_structured.json | 无需修改 | 0 |
| 288_structured.json | 需要修改 | 1 |
| 289_structured.json | 需要修改 | 1 |
| 290_structured.json | 需要修改 | 1 |
| 291_structured.json | 需要修改 | 1 |
| 292_structured.json | 需要修改 | 1 |
| 293_structured.json | 需要修改 | 1 |
| 294_structured.json | 需要修改 | 1 |
| 295_structured.json | 需要修改 | 1 |
| 296_structured.json | 无需修改 | 0 |
| 297_structured.json | 无需修改 | 0 |
| 298_structured.json | 需要修改 | 1 |
| 299_structured.json | 无需修改 | 0 |
| 300_structured.json | 无需修改 | 0 |

## 详细修改清单

### 252_structured.json

#### 问题1：行内换行空格
- **位置**: lyrics 字段
- **数量**: 2 处
- **需要修改的内容**:
  ```diff
  - 1. \nThe love that Jesus had for me,
  + 1.\nThe love that Jesus had for me,
  ```
  ```diff
  - 2. \nThe many sorrows that He bore,
  + 2.\nThe many sorrows that He bore,
  ```

### 253_structured.json

#### 问题1：缩写转换
- **位置**: lyrics 字段
- **数量**: 4 处
- **需要修改的内容**:
  ```diff
  - I yield my flick'ring torch to Thee;
  + I yield my flickering torch to Thee;
  ```
  ```diff
  - O Joy that seekest me thro' pain,
  + O Joy that seekest me through pain,
  ```
  ```diff
  - My heart restores its borrow'd ray,
  + My heart restores its borrowed ray,
  ```
  ```diff
  - That in Thy sunshine's blaze its day
  - May brighter, fairer be.
  + That in Thy sunshine's blaze its day
  + May brighter, fairer be.
  ```
  注：`wond'rous` 在规范列表中

### 254_structured.json

#### 问题1：行内换行空格
- **位置**: lyrics 字段
- **数量**: 多处
- **需要修改的内容**:
  ```diff
  - My Jesus, I love Thee, \n
  + My Jesus, I love Thee,\n
  ```
  (类似的多处行尾空格需要删除)

#### 问题2：缩写转换
- **位置**: lyrics 字段
- **数量**: 4 处
- **需要修改的内容**:
  ```diff
  - If ever I loved Thee, my Jesus, 'tis now.
  + If ever I loved Thee, my Jesus, it is now.
  ```

### 256_structured.json

#### 问题1：缩写转换
- **位置**: lyrics 字段
- **数量**: 2 处
- **需要修改的内容**:
  ```diff
  - Loving Him and ev'ryone.
  + Loving Him and everyone.
  ```
  ```diff
  - Love is trusting ev'rything,
  + Love is trusting everything,
  ```

### 257_structured.json

#### 问题1：缩写转换
- **位置**: lyrics 字段
- **数量**: 2 处
- **需要修改的内容**:
  ```diff
  - He redeem'd us, took away our sin,
  + He redeemed us, took away our sin,
  ```
  ```diff
  - Conquer'd death, lives now within.
  + Conquered death, lives now within.
  ```

### 258_structured.json

#### 问题1：缩写转换
- **位置**: lyrics 字段
- **数量**: 2 处
- **需要修改的内容**:
  ```diff
  - O words with heav'nly comfort fraught!
  + O words with heavenly comfort fraught!
  ```
  ```diff
  - When, by Thy grace, the vict'ry's won,
  + When, by Thy grace, the victory's won,
  ```

### 259_structured.json

#### 问题1：缩写转换
- **位置**: lyrics 字段
- **数量**: 3 处
- **需要修改的内容**:
  ```diff
  - Who thro' life has been my guide?
  + Who through life has been my guide?
  ```
  ```diff
  - Gives me grace for ev'ry trial,
  + Gives me grace for every trial,
  ```
  ```diff
  - Tho' my weary steps may falter,
  + Though my weary steps may falter,
  ```

### 260_structured.json

#### 问题1：缩写转换（特殊处理）
- **位置**: lyrics 字段
- **数量**: 4 处
- **说明**: 本首使用古英语/圣经语言风格的以-eth结尾的动词（leadeth, feedeth, bestoweth, floweth）。这些可能是诗歌风格的刻意选择，建议**人工确认**是否需要保留。
  ```diff
  - Where streams of living water flow,
  - My ransomed soul He leadeth,
  + Where streams of living water flow,
  + My ransomed soul He leads,
  ```
  (类似处理 feedeth, bestoweth, floweth)

### 261_structured.json

#### 问题1：缩写转换
- **位置**: lyrics 字段
- **数量**: 1 处
- **需要修改的内容**:
  ```diff
  - And heav'en, the heart's true home, will come at last.
  + And heaven, the heart's true home, will come at last.
  ```
  注：`heav'en` 是拼写错误

### 262_structured.json

#### 问题1：缩写转换
- **位置**: lyrics 字段
- **数量**: 1 处
- **需要修改的内容**:
  ```diff
  - O'er moor and fen, o'er crag and torrent, till
  + Over moor and fen, over crag and torrent, till
  ```

### 263_structured.json

#### 问题1：缩写转换
- **位置**: lyrics 字段
- **数量**: 2 处
- **需要修改的内容**:
  ```diff
  - Then trust in God thro' all thy days;
  + Then trust in God through all thy days;
  ```
  ```diff
  - Tho' dark thy way, still sing and praise;
  + Though dark thy way, still sing and praise;
  ```

### 264_structured.json

#### 问题1：缩写转换
- **位置**: lyrics 字段
- **数量**: 2 处
- **需要修改的内容**:
  ```diff
  - "Tho' thou hast sinned I'll pardon thee,
  + "Though thou hast sinned I'll pardon thee,
  ```
  ```diff
  - From ev'ry sin I'll pardon thee,
  + From every sin I'll pardon thee,
  ```

### 265_structured.json

#### 问题1：缩写转换
- **位置**: lyrics 字段
- **数量**: 2 处
- **需要修改的内容**:
  ```diff
  - Ev'rywhere He leads me I would follow on!
  + Everywhere He leads me I would follow on!
  ```
  ```diff
  - Ev'rywhere He leads me I would follow on!
  + Everywhere He leads me I would follow on!
  ```

### 266_structured.json

#### 问题1：缩写转换
- **位置**: lyrics 字段
- **数量**: 1 处
- **需要修改的内容**:
  ```diff
  - My heav'nly path is clear.
  + My heavenly path is clear.
  ```

### 267_structured.json

#### 问题1：缩写转换
- **位置**: lyrics 字段
- **数量**: 1 处
- **需要修改的内容**:
  ```diff
  - I'll go with Him thro' the garden,
  + I'll go with Him through the garden,
  ```

### 268_structured.json

#### 问题1：行内换行空格
- **位置**: lyrics 字段（副歌）
- **数量**: 多处
- **需要修改的内容**:
  ```diff
  - "I will guide thee, I will guide thee, \n
  + "I will guide thee, I will guide thee,\n
  ```
  ```diff
  - On the way from earth to heaven, \n
  + On the way from earth to heaven,\n
  ```

### 269_structured.json

#### 问题1：缩写转换
- **位置**: lyrics 字段
- **数量**: 3 处
- **需要修改的内容**:
  ```diff
  - Hiding rock and treach'rous shoal;
  + Hiding rock and treacherous shoal;
  ```
  ```diff
  - Boist'rous waves obey Thy will
  + Boisterous waves obey Thy will
  ```
  ```diff
  - Wondrous Sov'reign of the sea,
  + Wondrous Sovereign of the sea,
  ```

### 270_structured.json

#### 问题1：缩写转换
- **位置**: lyrics 字段
- **数量**: 3 处
- **需要修改的内容**:
  ```diff
  - Thro' ev'ry day, o'er all the way;
  + Through every day, over all the way;
  ```

### 271_structured.json

#### 问题1：缩写转换
- **位置**: lyrics 字段
- **数量**: 1 处
- **需要修改的内容**:
  ```diff
  - Poor and sinful tho' we be;
  + Poor and sinful though we be;
  ```

### 272_structured.json

#### 问题1：缩写转换
- **位置**: lyrics 字段
- **数量**: 2 处
- **需要修改的内容**:
  ```diff
  - Tho' the stormy clouds may hover o'er me,
  + Though the stormy clouds may hover over me,
  ```

### 274_structured.json

#### 问题1：缩写转换
- **位置**: lyrics 字段
- **数量**: 2 处
- **需要修改的内容**:
  ```diff
  - And 'mid earth's sorrows and its woe,
  + And amid earth's sorrows and its woe,
  ```
  ```diff
  - 'Tis heaven my Jesus here to know.
  + It is heaven my Jesus here to know.
  ```
  ```diff
  - O hallelujah, yes, 'tis heav'n!
  + O hallelujah, yes, it is heaven!
  ```
  ```diff
  - 'Tis heav'n to know my sins forgiv'n;
  + It is heaven to know my sins forgiven;
  ```

### 275_structured.json

#### 问题1：缩写转换
- **位置**: lyrics 字段
- **数量**: 3 处
- **需要修改的内容**:
  ```diff
  - Each vict'ry will help you some other to win;
  + Each victory will help you some other to win;
  ```
  ```diff
  - God's Name hold in rev'rence, nor take it in vain;
  + God's Name hold in reverence, nor take it in vain;
  ```
  ```diff
  - To him that o'ercometh God giveth a crown;
  + To him that overcometh God giveth a crown;
  ```

### 277_structured.json

#### 问题1：缩写转换
- **位置**: lyrics 字段
- **数量**: 1 处
- **需要修改的内容**:
  ```diff
  - Revealing Jesus Thro' the Word,
  + Revealing Jesus Through the Word,
  ```

### 279_structured.json

#### 问题1：拼写错误
- **位置**: lyrics 字段
- **数量**: 1 处
- **需要修改的内容**:
  ```diff
  - But 'twiill still be "this same Jesus,"
  + But 'twill still be "this same Jesus,"
  ```

### 280_structured.json

#### 问题1：缩写转换
- **位置**: lyrics 字段
- **数量**: 1 处
- **需要修改的内容**:
  ```diff
  - Born of His Spirit, wash'd in His blood.
  + Born of His Spirit, washed in His blood.
  ```

### 281_structured.json

#### 问题1：缩写转换
- **位置**: lyrics 字段
- **数量**: 2 处
- **需要修改的内容**:
  ```diff
  - And tho' my heart grows weary,
  + And though my heart grows weary,
  ```
  ```diff
  - I know that He is leading
  - Thro' all the stormy blast,
  + I know that He is leading
  + Through all the stormy blast,
  ```

### 284_structured.json

#### 问题1：行内换行空格
- **位置**: lyrics 字段
- **数量**: 多处
- **需要修改的内容**:
  ```diff
  - I need Thee ev'ry hour, \n
  + I need Thee every hour,\n
  ```
  (类似的多处行尾空格需要删除)

#### 问题2：缩写转换
- **位置**: lyrics 字段
- **数量**: 多处
- **需要修改的内容**:
  ```diff
  - I need Thee ev'ry hour,
  + I need Thee every hour,
  ```
  ```diff
  - Ev'ry hour I need Thee,
  + Every hour I need Thee,
  ```

### 285_structured.json

#### 问题1：缩写转换
- **位置**: lyrics 字段
- **数量**: 1 处
- **需要修改的内容**:
  ```diff
  - Tho' my way be hid in darkness,
  + Though my way be hid in darkness,
  ```

### 286_structured.json

#### 问题1：缩写转换
- **位置**: lyrics 字段
- **数量**: 3 处
- **需要修改的内容**:
  ```diff
  - Who doth follow the heav'nly way;
  + Who doth follow the heavenly way;
  ```
  ```diff
  - And the Saviour will e'er befriend;
  + And the Saviour will ever befriend;
  ```
  ```diff
  - Walking by faith in His love ev'ry day,
  + Walking by faith in His love every day,
  ```

### 288_structured.json

#### 问题1：缩写转换
- **位置**: lyrics 字段
- **数量**: 2 处
- **需要修改的内容**:
  ```diff
  - Simply trusting ev'ry day,
  + Simply trusting every day,
  ```
  ```diff
  - Trusting Him whate'er befall,
  + Trusting Him whatever befall,
  ```

### 289_structured.json

#### 问题1：缩写转换
- **位置**: lyrics 字段
- **数量**: 1 处
- **需要修改的内容**:
  ```diff
  - From Him Who spake as man ne'er spake,
  + From Him Who spake as man never spake,
  ```

### 290_structured.json

#### 问题1：行内换行空格
- **位置**: lyrics 字段
- **数量**: 多处
- **需要修改的内容**:
  所有行尾的空格需要删除

### 291_structured.json

#### 问题1：缩写转换
- **位置**: lyrics 字段
- **数量**: 1 处
- **需要修改的内容**:
  ```diff
  - There by His love o'ershaded,
  + There by His love o'ershaded,
  ```
  注：`o'ershaded` 不在规范列表中，但遵循相同模式（o'er + shaded），建议统一为 `overshaded`

### 292_structured.json

#### 问题1：缩写转换
- **位置**: lyrics 字段
- **数量**: 2 处
- **需要修改的内容**:
  ```diff
  - In ev'ry change He faithful will remain.
  + In every change He faithful will remain.
  ```
  ```diff
  - Be still, my soul: the hour is hast'ning on
  + Be still, my soul: the hour is hastening on
  ```

### 293_structured.json

#### 问题1：缩写转换/拼写错误
- **位置**: lyrics 字段
- **数量**: 1 处
- **需要修改的内容**:
  ```diff
  - I have ceased from my wander'ng and going astray,
  + I have ceased from my wandering and going astray,
  ```

### 294_structured.json

#### 问题1：缩写转换
- **位置**: lyrics 字段
- **数量**: 2 处
- **需要修改的内容**:
  ```diff
  - Tho' the trials of life
  + Though the trials of life
  ```
  ```diff
  - Troubles all fled away
  - And my night turn'd to day,
  + Troubles all fled away
  + And my night turned to day,
  ```

### 295_structured.json

#### 问题1：缩写转换
- **位置**: lyrics 字段
- **数量**: 2 处
- **需要修改的内容**:
  ```diff
  - My thirst was quench'd, my soul revived,
  + My thirst was quenched, my soul revived,
  ```
  ```diff
  - Till trav'ling days are done.
  + Till traveling days are done.
  ```

### 298_structured.json

#### 问题1：缩写转换
- **位置**: lyrics 字段
- **数量**: 2 处
- **需要修改的内容**:
  ```diff
  - O in grief He suffer'd on the cross,
  + O in grief He suffered on the cross,
  ```
  ```diff
  - Thro' all time Thou dost guide and keep,
  + Through all time Thou dost guide and keep,
  ```

## 修改汇总

| 问题类型 | 文件数 | 总处数 |
|----------|--------|--------|
| 行内换行空格 | 5 | 约20+ |
| 缩写转换 | 38 | 约60+ |
| 拼写错误 | 2 | 2 |
| **合计** | **43** | **约82+** |

## 需要特殊注意的文件

1. **260_structured.json**: 使用了古英语风格的动词后缀 `-eth`（leadeth, feedeth等），这些可能是诗歌风格的刻意选择，建议人工确认是否需要保留。

2. **261_structured.json**: `heav'en` 明显是拼写错误（应为 `heaven`）

3. **279_structured.json**: `'twiill` 是拼写错误（应为 `'twill`）

4. **291_structured.json**: `o'ershaded` 不在规范列表中，但遵循相同缩写模式

5. **293_structured.json**: `wander'ng` 是拼写错误（应为 `wandering`）

6. **251_structured.json**: 使用 `(Refrain)` 格式而不是 `[Refrain]`，与其他文件不一致，建议统一

## 建议

1. **优先处理明显的拼写错误**：261、279、293号文件的拼写错误应该首先修正

2. **Refain格式统一**：251号文件使用圆括号 `(Refrain)`，而其他文件使用方括号 `[Refrain]`，建议统一为方括号

3. **古英语风格保留**：对于260号文件的 `-eth` 结尾动词，建议保留原样，因为这是圣经/古典诗歌的常见风格

4. **跨行连字符**：本批次中未发现跨行连字符问题（如 `Fa-\nther`），这很好

5. **meter_name 检查**：本批次所有文件的 meter_name 字段格式都正确，没有发现大小写问题

6. **段落编号**：本批次所有文件的多节格式都有正确的段号（1.、2.、3.等），未发现单节文件，因此没有段落编号问题
