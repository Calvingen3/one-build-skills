---
name: ob-ui
description: Choose visual direction, UI component libraries, icons, motion, colors, and Chinese fonts from the curated 24-resource ONE BUILD catalog, validate on one real page, and codify rules in `DESIGN.md`. Use when defining or upgrading a product's UI style.
---

# UI 视觉选型与 DESIGN.md（ob-ui）

为产品确定视觉气质、组件库、配色、字体与交互反馈规范，先用真实页面验证搭配，再将确认后的视觉规则沉淀为 `DESIGN.md`（供后续所有 AI 与团队角色统一遵循）。

> 选型前，必须按需读取完整资源手册：[`references/ui-resources.md`](./references/ui-resources.md)（包含「按场景速查表」以及 5 大类共 24 个精选资源的特性、适用场景与官方链接）。

## 模型分工建议

- **视觉方向 / 布局 / 组件搭配 / 样稿搭建**：优先由 **Claude** 主导（前端与审美最强）；视觉大方向切换时，可先出 2–3 版样稿给用户挑，调配色、间距和样式细节直接按约定落位。
- **界面文案与交互精简（可选复审）**：样稿或文案初版出来后，可请 **Gemini（只读顾问）** 对照「给谁用、让人做成什么、当前文案与交互」过一遍，去掉 AI 味和多余解释性文案，主控核实后再采纳。

## 三步落地流程

### 第一步：确定视觉方向

1. 先读取根目录 `AGENTS.md` 及已有的产品事实（`docs/facts/page-structure.md`、`docs/facts/product-functions.md`、`docs/facts/technical-solution.md`），确认产品气质、目标用户和技术栈（例如是否使用 React / Tailwind CSS v4 / shadcn/ui）。
2. 打开 [`references/ui-resources.md`](./references/ui-resources.md)，从**场景速查表**和**「五、设计参考、配色与字体」**入手，和用户一起确定：
   - **参考气质**：挑选 1–2 个参考方向，写下具体喜欢的地方（如留白比例、标题衬线/无衬线字重、网格秩序、主按钮强调色）；
   - **配色体系**：确定品牌主色及浅/深色阶（可用 Radix Colors 生成 12 级 UI 色阶与透明度变体）；
   - **中文字体策略**：若涉及中文官网、内容页或品牌展示，用真实文案及生僻字检验字体覆盖与可读性（如参考 Anyway.Fonts）。
3. 视觉方向经用户确认后进入下一步。

### 第二步：挑选组件并做一页真实页面验证

1. 对照 [`references/ui-resources.md`](./references/ui-resources.md) 的五大类按需挑选，原则是**克制、先骨架后点缀**：
   - **先定 1 套基础功能组件/整套风格**（如 HeroUI、XiodUI、Spectrum UI、Arc UI，或带鲜明气质的 Animal Island UI、Inkra、Looseleaf），撑起表单、弹窗、表格与核心流程；
   - **再按具体需求补图标、头像、插画**（Mochi Icons、Humation、hairline）；
   - **最后仅在有真实价值的交互点加动效或 AI 专有组件**（React Bits / Pro、Rare UI Gooey Nav、Amicro、Notch Toast、ThreeUI、ascii.rest、Beautiful UI、OpenUI、Lucian UX/UI Prompt）；涉及许可条款（如 React Bits 的 MIT + Commons Clause）或付费方案时明确提醒用户。
2. **一页真实验证**：选一个最具代表性的核心页面（用真实中文文案与真实状态，而非假占位符），先搭出来实际跑通并检查：
   - 组件风格、字体、配色与内容是否协调；
   - 浅色/深色（如支持）、移动端与桌面端、键盘操作、禁用/错误/空状态是否过关；
   - 动效是否克制，不会抢走读标题或点主按钮的注意力。
3. 展示验证结果，根据用户反馈微调，直到视觉与交互搭配令人满意。

### 第三步：沉淀 `DESIGN.md` 并接入项目入口

将用户确认后的视觉规则写入项目根目录 `DESIGN.md`（若项目约定存放在 `docs/facts/DESIGN.md`，沿用原位置并在 `AGENTS.md` 指向同一处，避免双份维护）。

`DESIGN.md` 至少应写清以下 6 项可执行规则：
1. **视觉方向与参考气质**：具体排版特征、留白与信息密度原则；
2. **色彩与主题规范**：主色、中性色、语义色、12 级色阶及浅/深色规则；
3. **字体与字号层级**：中英文回退栈、标题/正文/代码/辅助文字规范；
4. **选定组件库与素材来源**：基础组件库、图标/插画/动效库及具体安装/引用约定；
5. **明确使用边界**：例如「所有表单统一用同一套输入框」「异步保存反馈统一用 Notch Toast」「背景动效只出现在首页，业务页禁用」；
6. **文案与交互禁区**：去掉多余的次要标签与解释性文字，空状态需配清晰下一步动作。

写入后：
- 在根目录 `AGENTS.md` 的资料入口中链接 `DESIGN.md`，确保后续产品画原型、研发写页面、测试核视觉时全部按此执行；
- 回读 `DESIGN.md` 与 `AGENTS.md`，核对内容与用户确认结果一致且链接有效。

**完成标准**：`DESIGN.md` 已回读核对并接入 `AGENTS.md`，向用户汇报文件路径和核心规则摘要，随后**暂停**等待下一步指令（下一步通常为 `/ob-milestones` 或 `/ob-team`）。
