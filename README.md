# Atlas Aesthetic Core · AI 审美图鉴

> **审美不是风格预设。它是对人、内容、形式、交互与证据的判断力。**

开源、框架中立的 AI 设计判断工具：帮助 AI 和设计/开发团队从「做一个好看的网站」推进到可解释、可复核的设计方案。不是 UI 组件库，不规定必须采用哪种色系、字体、视觉流派或动效库，也不宣称训练了模型。

[在线交互图鉴](https://design-atlas-guide.blissfulessay257.chatgpt.site/#aesthetic) · [独立 Skill 下载](https://design-atlas-guide.blissfulessay257.chatgpt.site/aesthetic/atlas-aesthetic-core-skill.zip)

**39 条初始规则 / 13 个维度 / 5 个场景 / 12 份来源入口 / 1 个可移植 Agent Skill**

## 为什么独立

| 审美工具层 | 职责 |
|---|---|
| 审美规则（本项目） | 判定是否有意义、清晰、可用、精致，给设计 brief 与验收证据 |
| Design Atlas 设计图鉴 | 可视化查阅不同设计语言、案例、组件库、动效及其 Skill |
| 现有应用、框架、MCP | 执行任务；按项目情况选择，不与本项目绑定 |

## 13 大维度 / Judgment dimensions

场景与审美方向、颜色与材质、尺寸与比例、间距与节奏、布局与响应式、字体与排版、图像/图标/细节、交互与状态、动态与动效、用户心理与认知、无障碍与包容、性能与韧性、信任与动销伦理。每条规则都有 ID、严重性、具体标准、所需证据和来源索引。

五个场景：`product`（SaaS/数字产品）、`editorial`（阅读内容）、`commerce`（电商订阅）、`landing`（品牌营销）、`mobile`（移动工具）。同一规则库采用不同场景权重。例如长文强调阅读排版，而高频后台强调交互与状态。

## 快速使用 / Quick start

Python 3.10+，核心 CLI 只用 Python 标准库，不需要 AI API、浏览器插件、Node、MCP 或账号。

```bash
# 解压后在仓库根目录直接运行
python -m atlas_aesthetics validate
python -m atlas_aesthetics list

python -m atlas_aesthetics brief --profile product \
  --product "项目工作台" --audience "运营和产品团队" \
  --goal "三步以内发现待办并执行" --constraints "保留现有组件"
python -m atlas_aesthetics template --profile product > audit.json

# 用实际截图、测试和测量证据填写 audit.json 后
python -m atlas_aesthetics score audit.json
python -m atlas_aesthetics score audit.json --gate
```

可选：在自己的虚拟环境中 `python -m pip install .`；需要可用的 setuptools 构建环境。安装后命令为 `atlas-aesthetics`。暂无 PyPI 发布，勿把同名第三方包视为本项目。

### 给 AI 使用

从本项目中下载/解压 `skill/atlas-aesthetic-core/`，放到客户端支持的 skills 目录，或直接要求 AI 读取该目录中的 `SKILL.md`。该目录含完整的规则、场景及便携 CLI，不依赖本仓库其他文件。让 AI 首先根据业务语境选审美方向，完成具体实现，然后拿实际设计和测试记录复盘；不需要让 AI 自动执行不可信安装指令。客户端的技能搜索和安装位置因版本而异。

使用提示词：

> 先使用 atlas-aesthetic-core 识别当前产品的主任务和受众，选最合适的场景权重；提出至少两个构图方向，做出选择并落实为视觉 token、响应式布局与状态系统。不要套模板。给出实际渲染截图与交互测试证据，用审美规则验收；不适用说明原因，未检查标为 unreviewed。

## 评分如何计算

各场景权重合计 100，维度内按严重性权重（critical=3, major=2, minor=1）。输入证据必须显式标记 pass / partial / fail / na / unreviewed；前三者得分为 1、0.5、0，na 需说明适用性理由并提供证据。已评估的加权分与检查覆盖率分别给出，不把未知当成功。公式、门槛及局限见 [审计协议](references/audit.md)。

- **blocked**：任一关键规则 partial 或 fail，不以其他高分抵消。
- **needs_evidence**：缺少任何规则证据、关键规则未知或带权维度完全不适用，不可冒充成功。
- **needs_improvement**：证据完整但综合分不足 80。
- **review_pass**：证据完整且可适用维度全部评估、关键规则通过、综合分至少 80；仅代表本次填报通过，不是自动认证。

`--gate` 在 blocked、needs_evidence、needs_improvement 时返回 2。数据格式错误退出 1。

## 来源与许可证

规则文字及 CLI 原创，独立综合公开来源。它**不是上游项目复制、合并或官方衍生产品**。初始来源：UI UX Pro Max、Impeccable、Taste Skill、Vercel Web Interface Guidelines、Anthropic Frontend Design Skill、OpenAI Frontend App Builder、WCAG、WAI APG、Laws of UX、NN/g、Core Web Vitals、FTC。来源 URL、许可证或阅读性质均在 [sources](references/SOURCES.md)；原始许可范围不可混淆。用户若另行安装第三方软件，应阅读对应许可证与当前官方安装说明。

我们使用 MIT 许可发布本项目原创内容与代码；第三方内容不随包重新分发。来源名称不表示与任何机构合作。规则、权重与判定阈值是可调整的工程基线，不是经过科学验证的通用审美分数。WCAG、应用商店、法律等要求应按实际细则独立审查。

## 参与维护

```bash
python -m atlas_aesthetics validate
python -m unittest discover -s tests -v
python package.py
```

编辑 `build_data.py` 中原始规则及来源，生成 JSON，修改 tests 并根据实际页面进行前后对照。禁止临时假数据包装成真实测试结果；欢迎提交新场景、规则、参考和公开可复现案例。见 [维护协议](references/MAINTENANCE.md)。

---

## English summary

Atlas Aesthetic Core is a portable, framework-neutral design reasoning and review toolkit. It provides a small evidence-driven ruleset, context-specific weights, structured briefs, and review gates. It does not select a mandatory aesthetic, score an uninspected screen, call an LLM, or certify conformance. Run locally with Python 3.10+, or give an agent the standalone Skill and ask it to actually render and inspect the work before completing the audit.

License: MIT (original project content and code only).
