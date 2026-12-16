# V3.0 执行与验收

E 为当前企业风技能目录，M 为同级的 ppt-master，P 为项目目录，调用时展开为绝对路径。先读 direction.md。所有中间材料由执行者维护。按项目实际情况写短句，优先复用提案和事实表。用户只需说明任务。

## 最小完整计划

在 P/analysis/editorial.json 先写 direction，运行 brief。取得素材、完成选案后补齐 pages 并运行 plan。参考下例的虚构数据只演示格式。

```json
{
  "direction":{
    "audience":"制造事业部总经理",
    "decision":"是否将二线试点扩大到三线",
    "setting":"会议投影，另发会后阅读版",
    "boundary":"试点表只覆盖二线，电费与三线收益未知",
    "reference":"参考B1保留建筑方向感。本案左侧是人脸，所以改为右文",
    "concept":"操作员与节电幅度共同说明试点的实际变化",
    "alternative":"满版趋势图缺少时间序列。全景压字又会遮住主体",
    "system":"按规范§III–V，冷色环境配白底，数字优先，三线计划用文字区分"
  },
  "pages":[{
    "question":"二线同产量下节电多少？",
    "claim":"二线同期用电量下降12%",
    "layout":"左侧现场与右侧同比证据",
    "basis":"操作员居左，右侧浅墙留给主指标，基期数据就近对齐",
    "alternative":"通栏图上压标题将挡住操作员，独立侧栏也会切掉机台",
    "path":"操作员→降幅→原值与现值→试点边界",
    "blocks":[["下降12%","核心变化","试点表第2行按(100−88)/100计算"],["100万度","基期","试点表2024年"],["88万度","现期","试点表2025年"],["二线","范围","试点记录"]],
    "visuals":{"workshop.jpg":["展示二线现场，不证明三线进度",[0.03,0.15,0.35,0.60]]},
    "art":{
      "new":"同产量减少12万度，限定二线",
      "focus":"右上降幅，画面左侧是操作员",
      "hierarchy":"降幅独立放大，基期和现期同一基线",
      "connection":"机台水平线延伸到对照数字，利用墙面承接文字",
      "photo":"人物轮廓清楚，右墙明亮，另一个机台特写缺少现场范围",
      "metric":{"value":"下降12%","object":"二线","scope":"同产量"},
      "pilot":true,
      "comparison":"A全景压住操作员面部，B保留工程师与整机，下降12%在右墙清晰可读"
    }
  }]
}
```

- direction 中的 reference 允许写无外部参考时的行业依据或品牌规范。brief 不依赖图片。所有页面包括封面均有 art.new、focus、hierarchy、connection，可用版面留白、分组或共同基线解释无图页。
- blocks 每项依次为会出现在页面的连续关键短语、信息任务、可追溯的出处或计算说明。把“约”“计划”“最多”等影响事实的词留在短语里。锚词必须能从 SVG、PPTX 原生文字和导出 PDF 中检出。原生图表数字另用 M 的图表流程校验，锚词可取图旁结论。来源仍需亲自核对。
- visuals 是每个图片文件名到 [图像任务, 原图归一化左上右下主体框] 的映射。图像主角、工作端或重要标志都要保护。同图多次出现、多个焦点、非矩形裁切、组合变换的复杂情形逐处查看。无图写 {}。有图填写 art.photo。换图时填顶层页字段 retired，例如 ["old.jpg","旧图作者独有片段"]，核对来源、备注及图注。请勿用新裁切反向缩小主体框来通过检查。
- 主数据页填写 art.metric。value 带限定与单位并写进 blocks。object 和 scope 填页面正文能找到的对象和口径短语。数值位于图表内时，保留一条可编辑的解读。没有主指标时省略该字段，在 hierarchy 解释主次。共用相同刻度的连续对照在对应页填 repeat_reason。架构页使用页面级 diagram:true，art.relation 写真实关系与方向。高风险试排页 art.pilot:true，art.comparison 记录实际小样差别和取舍。不得假装看过未生成的小样。

## 执行顺序

```bash
python3 "$E/scripts/editorial.py" brief "$P"
python3 "$E/scripts/editorial.py" plan "$P"
python3 "$E/scripts/editorial.py" audit "$P"
# 完成 M 的 SVG 终检、备注、原生导出后
python3 "$E/scripts/editorial.py" proof "$P" "$P/exports/report.pptx"
# 复杂叠层、数字混排或清晰度争议时用此命令替代或重做上一项
python3 "$E/scripts/editorial.py" proof "$P" "$P/exports/report.pptx" --detail
# 看过最终图，处理问题并记录后
python3 "$E/scripts/editorial.py" finish "$P"
```

旧项目可在 plan / audit / proof 命令末加 --legacy 作诊断，使用项目副本避免覆盖原有验收记录。旧稿迁移时补齐 direction 和 art，去掉开关后完整复验。V3 的 finish 不能用旧记录签收。新项目一律使用完整流程。

## 按实际画面审稿

输出在 P/validation/editorial。overview.jpg 为节奏总览，pairNN.png 为按单页宽约 1000 像素、每组最多两页的参考对照图。两者需要 montage。pNN.png 宽 1920，--detail 时宽 3840，等比渲染。默认 16:9 对应 1080p 和 2160p。按 proof.json 的本轮清单查看，避免误取旧图。用相同可见宽度对比参考和成稿，逐页查主体与字形，复杂边缘放至 100% 验证。严禁只看全稿缩略图判断锐度。分辨率提升无法恢复源图失去的细节。

- FIX 表示需要解决的文件或数据问题。REVIEW 是需核对的信号，可核实为合理特例。重复构图、字号比、主指标显著性、图标线宽、疑似占位、数值单位分离、行框交叠、边界和栅格放大均为启发式判断。BURIED 在字号接近正文或嵌入长句时提示，非字号硬指标。UNIT 也可能是有意的独立文本框。RASTER 可能来自透明效果。比对图层坐标和局部实际画面再决定。
- 检查器只对简单图框、矩形覆盖和普通线性渐变做稀疏采样。不会识别人脸、验证事实、测出艺术质量，也不能检测所有图文遮挡、光学偏移、颜色对比或可编辑性。真实摄影与情境素材的区别必须由人读来源。原生对象数量不能代替实际编辑验证。
- 仅缩小字号仍有孤字时查看单个文本框，尝试按词组重新断行，或将主数字与单位拆成同一语义组内独立原生文字并光学对齐。重导后查看 PDF 和 PNG。不可删掉单位、约数或数据范围。中文缺字处理见下。
- 先改根因，再复核相邻页、所有同类实例和之前已修复的问题。改动源文件后重跑 audit、M 终检和导出、proof。只改审稿意见时重跑 finish。单纯为通过检查而清除信号、伪造摘要或批量生成审稿记录均不可接受。

在同目录手写 review.json。digest 取本轮 proof 输出的 12 位摘要。按页顺序写 seen、takeaway、decision 和 result。保留用 keep，修复后用 fixed 并填写 before 和 after。每项信号按 proof.json 的 warnings 从 1 开始逐条对应，无信号时 signals 用 {}。每个维度必须给出可复核的观察，确实不适用时说明原因。示例如下。

```json
{
  "digest":"替换为本轮摘要",
  "sequence":"单页自足，试点范围紧随降幅",
  "weakest":"第一版机台过亮，抢走降幅的注意力",
  "dimensions":{
    "art":"主体与试点现场属于同一取景",
    "photo":"脸部完整，机台亮斑已避开文字",
    "message":"第一落点为降幅，下方见证据",
    "space":"右侧留白容纳两行对照",
    "type":"数值、百分号和限定在同一基线",
    "brand":"冷色只突出数据，次要信息用深灰",
    "data":"按试点表重算12%，未推算三线收益",
    "sequence":"单页由现场落到可比数据",
    "render":"全高清下无孤字，原生数字可选"
  },
  "pages":[{"seen":"右墙的下降12%与左脸无重合","takeaway":"二线同产量减少12万度","result":"fixed","decision":"保留现场和同比值的关联","before":"数字压到机台反光处","after":"移到右墙后字底稳定"}],
  "signals":{},
  "open_issues":[]
}
```

未解决的问题列入 open_issues，修复完成才清空。finish 核对文件摘要、证据、观察覆盖和未决事项，无法判定文字评语是否属实。确实缺乏工具或无法验证时，说明具体缺口并完成可交付部分，不把内部手续转嫁给用户。

## 中文缺字修复

proof 同时比对 PPTX 各页原生汉字与 PDF 的汉字频次差集。遇到 CJK 信号先肉眼确认是否真的缺字，重叠、隐藏文字、PDF 提取顺序与符号映射也可能干扰提取。只有在本轮新制、单一字体的中文稿，明确指定的主题字体存在且发现 +mn / +mj 别名渲染异常时，才运行下列命令。保留原稿，目标名必须未被占用。优先选当前设计规定且已安装的字体。如果是多字体、品牌模板或保版任务，回到源端逐字族处理，不要全局替换。

```bash
python3 "$E/scripts/cjk.py" "$P/exports/report.pptx" "$P/exports/report-cjk.pptx" --family "Noto Sans CJK SC"
python3 "$E/scripts/editorial.py" proof "$P" "$P/exports/report-cjk.pptx"
```

以复验成功的副本继续审稿。若仍有缺字或误报，以逐页画面和原始文本为依据追查，说明不能自动验证的细节。不要修改用户提供的源文件。
