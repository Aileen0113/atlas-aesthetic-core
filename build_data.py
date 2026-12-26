"""Build the canonical original rule library and portfolio profiles."""
import json
from pathlib import Path
from datetime import date
ROOT=Path(__file__).resolve().parent
S=[
("uipro","UI UX Pro Max","Next Level Builder","https://github.com/nextlevelbuilder/ui-ux-pro-max-skill","MIT (root LICENSE; check CLI separately)","Contextual color, typography, UX and product guidance"),
("impeccable","Impeccable","Paul Bakaus","https://github.com/pbakaus/impeccable","Apache-2.0","Critique, audit, implementation and rendered polish"),
("taste","Taste Skill","Leonxlnx","https://github.com/Leonxlnx/taste-skill","MIT","Art direction, reference selection, browser verification"),
("vercel","Web Interface Guidelines","Vercel Labs","https://github.com/vercel-labs/web-interface-guidelines","MIT","Observable interaction, accessibility and web robustness"),
("anthropic","Frontend Design Skill","Anthropic","https://github.com/anthropics/skills/tree/main/skills/frontend-design","Apache-2.0 (skill-specific LICENSE.txt)","Original art direction and non-generic design"),
("openai","Frontend App Builder","OpenAI","https://github.com/openai/plugins/tree/main/plugins/build-web-apps/skills/frontend-app-builder","MIT (build-web-apps plugin metadata)","Reference-to-render, component system and browser QA"),
("wcag","WCAG 2.2","W3C","https://www.w3.org/TR/WCAG22/","Published standard; not an OSS code claim","Accessibility success criteria"),
("apg","ARIA Authoring Practices","W3C WAI","https://www.w3.org/WAI/ARIA/apg/","Published guidance; not an OSS code claim","Keyboard, focus and semantic patterns"),
("laws","Laws of UX","Jon Yablonski","https://lawsofux.com/laws/","Published reference; not an OSS code claim","Cognitive load, Fitts's law, grouping, mental models"),
("nng","Usability Heuristics","Nielsen Norman Group","https://www.nngroup.com/articles/ten-usability-heuristics/","Published reference; not an OSS code claim","Feedback, error prevention, match real world, consistency"),
("vitals","Core Web Vitals","Web.dev / Google","https://web.dev/articles/vitals","Published reference; not an OSS code claim","Performance measurement and layout stability"),
("ftc","Dark Patterns","FTC","https://www.ftc.gov/reports/bringing-dark-patterns-light","Public report; not an OSS code claim","Transparent choices and consumer protection")
]
# Each rule is an original synthesis; sources are supporting references, not text copied.
data=[
("direction","场景与审美方向","Purpose, brand fit and art direction",[
("DIR-01","明确主任务与创意方向","critical","在设计前标记主任务、用户、场景和情绪目标；说明选择的视觉语言为何符合任务。","产品 brief / 主路径 / 设计方向理由","impeccable taste anthropic openai"),
("DIR-02","不以模板替代意图","major","先从内容关系选择构图，而非默认居中首屏、等宽三卡、渐变；在该场景的两个可行方向中明确取舍。","两种构图草案或原型及取舍记录","anthropic taste impeccable"),
("DIR-03","建立连续的品牌语言","major","同一产品跨页面保持材质、图标、字形、互动反馈与语气一致；允许具备明确作用的变化。","至少两页截图与共享 tokens","openai anthropic uipro")]),
("color","颜色与材质","Color, contrast and visual depth",[
("COL-01","用语义色组织界面","major","定义背景、表层、正文、弱化、主动作、状态色；避免同一种强调色同时承担冲突语义。","色板 / token 表 / 实际页面示例","uipro openai impeccable"),
("COL-02","状态不依赖颜色独立传达","critical","错误、成功、选择等使用文本或可区分形态补充颜色，灰度下仍能判断。","灰度截图及各状态对照","wcag vercel"),
("COL-03","明暗层次和材质有理由","major","使用留白、边界、阴影、对比或纹理建立层次；只在符合品牌与任务的区域用装饰。","正常/暗色模式截图或不适用理由","impeccable taste")]),
("scale","尺寸与比例","Sizing, targets and hierarchy",[
("SIZ-01","用角色定义尺寸等级","major","标题、正文、控件、媒体各有稳定大小；相同语义角色尽量统一比例，避免无意义的尺寸跳跃。","字号/尺寸 token 表与实屏截图","uipro anthropic"),
("SIZ-02","触摸与鼠标目标可操作","critical","验证指针目标满足 WCAG 2.2 AA 的 24×24 CSS px 条件或注明适用例外；触屏优先更宽裕空间并符合平台规范。","目标尺寸或适用例外、触屏验证","wcag apg vercel"),
("SIZ-03","内容比例服从任务","major","图形、文字和操作区围绕最重要的任务分配面积，支持不同屏宽，不用大间距掩盖空内容。","移动/桌面截图和主路径标注","openai taste")]),
("spacing","间距与节奏","Spacing, alignment and rhythm",[
("SPA-01","用间距表示关系","major","同组内容的距离明显小于跨组距离；定义一组间距 token，并用网格对齐主要边缘。","间距 token 与组间对比截图","uipro impeccable"),
("SPA-02","密度符合场景","major","数据后台优先扫描效率，品牌内容优先呼吸感，紧凑与宽松有目的而非全局写死。","关键列表/内容区截图与密度理由","impeccable taste"),
("SPA-03","留白是结构而非装饰","minor","保留聚焦和可读边距，检查局部的不规则间隔与不必要分隔线。","截图标注 / 视觉走查","impeccable anthropic")]),
("layout","布局与响应式","Grid, composition and reflow",[
("LAY-01","视觉阅读顺序与任务顺序一致","major","在首屏和主要流程中用位置、尺寸、对比组织优先级，并确保 DOM/阅读顺序合理。","首屏、DOM/可访问性树、任务流","openai nng apg"),
("LAY-02","小屏内容可重排","critical","在适用的 WCAG 2.2 AA 重排条件下验证窄宽度与缩放，不产生阻碍阅读或使用的横向滚动；双向表格等例外须注明。","典型手机宽度 / 320 CSS px / 适用例外","wcag vercel"),
("LAY-03","故意选择密度与平衡","major","构图应适配内容关系；重点可以不对称，次级区域不应争夺相同视觉权重。","桌面、平板、移动截图及取舍","anthropic taste openai")]),
("typography","字体与排版","Type hierarchy, measure and language",[
("TYP-01","清晰的排版角色","major","使用可读字体和有限的字号/字重角色表达层级；字号、行距、字距按实际字体与语言调校。","字体 token / 两种语言或长文本示例","anthropic uipro impeccable"),
("TYP-02","阅读区宽度可控","major","长正文避免过宽行长，段落留白和标题层级稳定；CJK 不能机械照搬拉丁字母长度规则。","长文截图 / 行宽与阅读测试","impeccable vercel"),
("TYP-03","适应缩放与长字符串","critical","检查文本放大至 200% 仍可读可用；长标题、数字、URL、错误信息不会被无意义截断。","200% 放大截图及长字符串示例","wcag vercel")]),
("imagery","图像、图标与细节","Imagery, iconography and craftsmanship",[
("IMG-01","图像对内容有贡献","major","选择能说明产品价值、支持判断或形成品牌情绪的真实授权素材；避免随机背景或假产品示意误导。","资产来源与授权记录、实际界面截图","taste openai"),
("IMG-02","图标语言一致","minor","线宽、比例、圆角与容器对齐统一；图标与文字按视觉重心微调，重要动作有清楚名称。","图标组截图及控件对照","uipro impeccable"),
("IMG-03","内容与图像比例真实","major","图像保留合理构图与裁切，避免压扁、变形；确保低宽度和高分辨率下主体清晰。","不同宽度截图、图片比例/清晰度","openai vercel")]),
("interaction","交互与状态","Interaction and state clarity",[
("INT-01","关键控制可理解且实际可用","critical","所有关键互动有明确动作名；可见控件真实可操作，不仅依赖 hover/拖动，键盘路径不能被阻塞。","键盘走查 / 触屏路径及完成功能","wcag apg vercel"),
("INT-02","关键状态覆盖","major","为加载、空、已完成、错误、禁用和处理中按实际业务选取状态；反馈说明发生了什么及可做什么。","状态截图、实际任务测试","nng impeccable"),
("INT-03","危险动作可恢复","critical","提交、删除、支付等根据风险设置确认、撤销或复核；不因模糊反馈产生重复操作。","真实或沙盒任务测试、错误恢复记录","nng vercel wcag")]),
("motion","动态与动效","Motion intent, timing and accessibility",[
("MOT-01","动效服务方向、关系或反馈","major","为进入/退出、状态变更、反馈分别说明目的，少量主叙事动画优先于处处浮动；动画不能掩盖内容。","动效目的表 / 实屏录像","impeccable taste anthropic"),
("MOT-02","时间节奏与性能稳定","major","短反馈与长叙事采用不同的时间和曲线；避免大面积布局抖动，优先 transform/opacity 或经测量的方案。","时间轴/缓动定义、性能录制","vercel impeccable"),
("MOT-03","减少动效与控制","critical","遵循 prefers-reduced-motion，必要时提供立即结束或暂停控制；不会产生无法绕开的闪烁、滚动或自动运动。","减少动效实测、自动运动控制验证","wcag vercel")]),
("psychology","用户心理与认知","Cognition, decision and mental models",[
("PSY-01","减轻认知负担","major","优先呈现与当下任务相关的信息，将复杂选项渐进展开；不把所有选项当成同等重要。","主任务测试、选择数量与分组解释","laws nng"),
("PSY-02","符合已有心智模型","major","导航、名称和反馈用用户能理解的表达；需要创新时给清晰提示和可回退方式。","目标用户任务测试、导航命名解释","laws nng"),
("PSY-03","形成有意义的反馈闭环","minor","重要进度可见，让用户知道下一步；在流程完成后明确结果，避免无意义的奖励或强制刺激。","任务路径/完成反馈截图","laws nng")]),
("accessibility","无障碍与包容","Accessible, inclusive use",[
("ACC-01","正文与控件对比度","critical","按 WCAG 2.2 AA 测量适用的文字对比度：普通文字至少 4.5:1，大文字至少 3:1；适用非文本控件按相应准则。","逐项对比度测量、背景色与例外依据","wcag vercel"),
("ACC-02","键盘焦点和语义","critical","关键流程可用键盘完成；焦点可见且不被遮挡，顺序合理；有必要的可访问名称和角色。","键盘实测、焦点截图、语义检验","wcag apg vercel"),
("ACC-03","媒体与输入有替代方式","critical","给有信息意义的图像可用替代文本、表单明确标签、错误解释；多媒体按适用标准提供替代。","语义树检查、表单/媒体测试","wcag apg")]),
("performance","性能与韧性","Responsive feedback and resilience",[
("PER-01","真实设备可测的性能预算","major","定义对应场景的加载、互动和视觉稳定性预算；生产阶段优先使用真实用户数据，开发阶段记录实验条件。","LCP/INP/CLS 或场景性能证据与预算","vitals vercel"),
("PER-02","资源有合理加载策略","major","图像尺寸固定或预留比例，按需加载，动效仅在需要时启用；优先避免布局突变和阻塞操作。","网络/性能工具记录与截图","vitals openai"),
("PER-03","弱网与长内容也能继续","major","测试慢网、断网、空数据、长内容、错误恢复；不因漂亮动画阻止核心任务。","弱网与失败测试记录","vercel impeccable")]),
("ethics","信任与动销伦理","Trust, ethical conversion and clarity",[
("ETH-01","真实价格和选择","critical","涉及交易或订阅时，在确认前清晰展示总价、条件与取消路径；营销承诺与交付一致。","测试结账/订阅路径、价格说明或不适用理由","ftc nng"),
("ETH-02","不利用误导或强迫提高转化","critical","不采用虚假倒计时、假库存、隐藏拒绝、误导性默认选择或阻止取消的布局。","弹窗、订阅/同意控件或相关流程审查","ftc laws"),
("ETH-03","自主与数据最小化","major","明确收集信息的用途；避免非必要步骤与数据，以用户任务成功和满意为目标。","表单、权限请求、用户路径说明","ftc nng")])
]
rule=[]
for axis,zh,en,items in data:
 for id,title,severity,criterion,evidence,sources in items:
  rule.append(dict(id=id,dimension=axis,title=title,severity=severity,criterion=criterion,evidence=evidence,sources=sources.split(),applicability="按实际产品功能评估；不适用须说明理由，不能用来逃避关键检查。"))
out={"schema_version":1,"version":"0.1.0","verified_at":"2026-12-26","license":"MIT","description":"Original framework-neutral design judgment synthesis; not official upstream content.","dimensions":[{"id":a,"name":z,"name_en":e} for a,z,e,_ in data],"sources":[dict(zip(("id","name","author","url","license_or_access","focus"),s)) for s in S],"rules":rule}
(ROOT/"atlas_aesthetics"/"rules.json").write_text(json.dumps(out,indent=2,ensure_ascii=False)+"\n")
# Weights are product-specific, illustrative; users may justify overrides.
axes=[i[0] for i in data]
prof=[
("product","数字产品 / SaaS","高频流程、导航与状态、稳定而清楚的任务体验",[8,7,6,8,10,8,4,14,5,9,10,8,3]),
("editorial","编辑出版 / 内容","精致排版、阅读连贯、叙事与创意方向",[12,8,6,8,10,16,11,5,4,6,9,4,1]),
("commerce","电商 / 订阅服务","真实商品与价格、比较决策、可靠结账",[6,7,6,6,9,7,9,12,4,8,9,6,11]),
("landing","品牌官网 / 活动","清晰定位、差异化艺术方向、真实价值主张",[14,10,7,8,10,9,12,6,7,5,5,5,2]),
("mobile","移动端 / 工具","小屏可用、触控与可访问性、反馈直接",[6,7,10,6,10,9,5,13,6,9,10,6,3])
]
profiles={"version":1,"profiles":[{"id":i,"name":n,"intent":v,"weights":dict(zip(axes,w))} for i,n,v,w in prof]}
assert all(sum(p["weights"].values())==100 for p in profiles["profiles"])
(ROOT/"atlas_aesthetics"/"profiles.json").write_text(json.dumps(profiles,indent=2,ensure_ascii=False)+"\n")
print(len(out["rules"]), "rules,",len(axes),"dimensions,",len(prof),"profiles,",len(S),"sources")
