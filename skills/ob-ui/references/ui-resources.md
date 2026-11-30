# UI 界面资源库（按场景速查与完整目录）

想给页面换一种气质，可以从参考网站和字体入手。已经知道要做什么，就按按钮、表单、图标、动效这些具体需求找。每个条目都给了一个可以先试的小场景。

## 按你现在要做的事找

| 你需要什么 | 可以先看 |
| --- | --- |
| 把表单、弹窗和表格做得统一 | HeroUI、XiodUI |
| 给已有 React 项目补组件或页面区块 | Spectrum UI、Arc UI |
| 找一套自带鲜明风格的界面 | Animal Island UI、Inkra、Looseleaf |
| 给现有页面加一处动效或反馈 | React Bits、Amicro、Rare UI、Notch Toast |
| 做有明显视觉记忆点的首屏 | ThreeUI、React Bits Pro、ascii.rest |
| 补图标、头像或空状态插画 | Mochi Icons、Humation、hairline |
| 做 AI 对话、审批或生成式界面 | Beautiful UI、OpenUI 的 Vercel Eve 示例 |
| 找审美参考，定配色和中文字体 | SearchSystem、Designeer、Radix Colors、Anyway.Fonts |
| 让 AI 参照一个能操作的界面来做 | Lucian UX/UI Prompt |

## 一、功能组件与整套界面风格

### 01 HeroUI

**特性**　基于 React Aria 和 Tailwind CSS v4 的 React 组件库。除了按钮、输入框和弹窗，还提供日期范围选择、自动补全、表格等适合实际业务的控件。 [React 组件目录](https://heroui.com/en/docs/react/components)

**适合**　管理后台、管理工具和会员设置页。可以先搭一张包含筛选、表格和编辑弹窗的页面，看看键盘操作、错误提示和禁用状态是否符合需求。

### 02 XiodUI

**特性**　基于 Base UI 和 Tailwind CSS v4，提供深浅主题、预设配色与原生 CSS 动画。通过 npm 安装后按组件导入，项目需要配置 Tailwind CSS v4。 [XiodUI 官网与接入说明](https://ui.xiod.dev/)

**适合**　希望用一套主题管理仪表盘、设置页和表单的 React 项目。可以先用真实数据搭一页设置界面，在浅色、深色主题下比较输入框、开关和按钮的状态。

### 03 Spectrum UI

**特性**　提供 React 单个组件和可复用的页面区块。目录里既有表格、抽屉，也有动画卡片、命令搜索和 AI 对话卡片。源码可以直接复制，也可以通过 shadcn CLI 加到项目里。 [Spectrum UI 组件目录](https://ui.spectrumhq.in/docs)

**适合**　已经在用 React、Tailwind CSS 或 shadcn/ui，想快速搭出一段产品界面。比如做一个「搜索入口＋结果列表」的原型，先试命令搜索，再按文档补上它需要的依赖。

### 04 Arc UI

**特性**　按单个组件、页面区块和完整界面提供 React 源码。包含复制按钮、长按确认、可展开搜索等带操作反馈的控件。目录有免费和 Pro 条目，可手动复制或通过 shadcn CLI 接入。 [Arc UI 使用文档](https://uiarc.dev/docs/introduction)

**适合**　想改进产品内的日常操作。比如让复制按钮在点击后短暂显示「已复制」，或者给需要谨慎处理的操作设计一个长按确认。

### 05 Animal Island UI

**特性**　带有原创海岛风格的 React 组件库，圆润的形状、图标和动画有统一的视觉语言。可以在 React 项目里安装组件，也有供 AI 编程工具使用的 Skill 和独立 HTML 生成提示词。 [AI 接入页面](https://guokaigdg.github.io/animal-island-ui/#/skill) · [项目文档](https://github.com/guokaigdg/animal-island-ui)

**适合**　轻松的学习工具、社区活动页、打卡产品。可以先做一张包含按钮、选择项和提示反馈的报名表，看看这套可爱风格和内容是否搭配。

### 06 Inkra

**特性**　铅笔笔触、纸张纹理和手写感字体构成的 React 组件库。表单控件保留原生 HTML 语义，配色、字体和笔触可以自定义。通过 `@inkra/react` 安装并引入样式。 [Inkra 在线示例](https://inkrajs.github.io/) · [中文接入指南](https://github.com/inkrajs/inkra/blob/main/README.zh-CN.md)

**适合**　读书笔记、手账、创作工具。可以先做一张手写风的笔记表单，用真实中文内容检查字体覆盖和正文可读性。

### 07 Looseleaf

**特性**　纸面、墨线、贴纸和印章风格的 React 组件。沿用 shadcn/ui 的组件结构和属性命名，并提供整段登录、侧栏和设置区块。使用 Tailwind CSS v4 与 Radix，可通过 shadcn 注册表把源码加入项目。 [Looseleaf 组件预览](https://kevintngo.github.io/looseleaf/#/components) · [安装说明](https://github.com/kevintngo/looseleaf)

**适合**　已经有 shadcn/ui 项目，想尝试纸质手绘风。比如保留现有的登录逻辑，先替换登录区块的外观，再试贴纸和印章能否用来标记状态。

## 二、动效、交互反馈与视觉特效

### 08 React Bits

**特性**　可复制源码的 React 动效库，涵盖文字、鼠标交互、卡片和背景。官方提供 JavaScript、TypeScript 以及普通 CSS、Tailwind CSS 的组合版本。免费版采用 MIT + Commons Clause，使用或分发前可以查看具体条款。 [React Bits 介绍与许可](https://reactbits.dev/get-started/introduction)

**适合**　作品集、产品首页和活动页。比如用 Cursor Grid 给首屏背景加鼠标响应，或者用 Click Spark 给某次点击加反馈。先选一处，看看它会不会抢走读标题或点按钮时的注意力。

### 09 React Bits Pro

**特性**　付费版提供更多文字、背景、光标和 3D 动效，也有定价、功能介绍、后台界面等页面区块和整页模板。通过授权密钥和 shadcn 注册表取得源码，可用内容取决于购买方案。 [React Bits Pro 文档](https://pro.reactbits.dev/docs/introduction) · [安装说明](https://pro.reactbits.dev/docs/installation)

**适合**　需要反复制作产品发布页、客户项目或应用原型，希望复用整段页面结构的人。可以先在目录里确认首屏、定价表、常见问题等需要的区块，再决定购买哪个方案。

### 10 Rare UI · Gooey Nav

**特性**　用 Motion 实现的 React 导航。点击后，选中项会像从黏在一起的胶囊中分离出来。组件支持链接、自定义选中状态与图标，可按官方示例用 shadcn CLI 添加。 [Gooey Nav 演示与安装](https://www.rareui.com/components/gooeynav) · [组件源码](https://github.com/swamimalode07/rare-ui/blob/main/components/ui/gooey-nav.tsx)

**适合**　作品集里「作品、关于、联系」一类选项较少的导航，或者同页视图切换。接入时一起检查手机上标签能否读清，以及刷新或返回后是否仍显示正确的选中项。

### 11 Amicro

**特性**　基于 React 和 Motion 的微交互集合，有磁吸按钮、悬停倾斜卡片和文字渐入等。可通过项目自己的 CLI 或 shadcn 注册表引入具体组件。 [按钮演示](https://amicro.dev/buttons) · [项目文档](https://github.com/Subhan-code/Amicro--Micro-transitions-)

**适合**　已有页面，只想细化按钮或卡片的反馈。比如给作品集的主要按钮加轻微的磁吸效果，再检查触屏和键盘操作时，按钮本身是否依然好找、好按。

### 12 Notch Toast

**特性**　React 的短暂通知组件，可以让同一个通知在「处理中、成功、失败」之间原地变形。支持屏幕边缘的刘海式布局和浮动布局，可跟随异步任务的结果更新。 [Notch Toast 演示](https://notch.devsethi.me/) · [安装和状态用法](https://github.com/Devsethi3/notch-toast)

**适合**　文件上传、设置保存、生成结果等需要反馈过程的操作。比如用户点击导出后，先显示「正在导出」，任务完成后在同一位置改成「导出完成」。

### 13 ThreeUI

**特性**　提供 Three.js 组件、交互着色器、WebGL 背景和完整网页模板。官方有 React 安装入口，另有 Pro 方案，具体源码和模板的可用范围可在对应条目查看。 [ThreeUI 目录](https://threeui.com/browse) · [React 安装](https://threeui.com/installation) · [Pro 方案](https://threeui.com/pricing)

**适合**　3D 产品展示、创意作品集、需要动态材质的品牌首屏。可以先试一个小场景，用手机确认加载时间和操作流畅度，为不适合播放的设备保留静态画面。

### 14 ascii.rest · Boot Log

**特性**　用等宽字符绘制动画的资源库。Boot Log 模拟电脑启动时滚动输出的自检日志，页面提供 HTML、React、Astro 和 TypeScript 等用法。 [Boot Log 演示与代码](https://ascii.rest/boot-log/)

**适合**　终端风的开发者主页、黑客松展示和复古游戏式页面。可以用它做一小段装饰性开场。若要表达真实加载进度，单独显示实际进度和结果。

## 三、图标、头像与插画

### 15 Mochi Icons

**特性**　有彩色贴纸风 Sticker 和像素风 Pixels 两个系列。网站可以预览不同尺寸，复制 SVG 或 JSX，也可以在 React 项目里按需导入图标。 [Mochi Icons 官网](https://mochi-icons.com/) · [Sticker 图标库](https://mochi-icons.com/library/sticker) · [Pixels 图标库](https://mochi-icons.com/library/pixels)

**适合**　学习产品的奖励、收藏入口或欢迎页。Sticker 可以先试在一张成就卡片上，Pixels 则适合已经使用像素风排版和边框的界面。

### 16 Humation

**特性**　把手绘 SVG 部件组合成默认头像。同一个素材包版本里，同一个种子值会生成相同头像，渲染在应用内部完成。提供 React、独立核心包和 Swift 用法。 [Humation 文档](https://docs.humation.app/)

**适合**　社区、聊天列表和评论区的默认头像。把稳定的用户 ID 传给它，同一用户在列表和个人主页就能显示相同的头像。

### 17 hairline

**特性**　可交互的细线 SVG 插画。图集包含设备、终端、连接和空状态等主题，可以预览、复制代码，也提供 React 和普通网页的使用方式。 [hairline 图集](https://hairline.lucasmarkes.com/figures) · [接入文档](https://hairline.lucasmarkes.com/docs)

**适合**　开发工具和仪表盘。比如「没有搜索结果」时配一个放大镜插画，旁边保留清楚的文字与「清除筛选」按钮，让用户知道下一步能做什么。

## 四、AI 产品界面与可复用提示词

### 18 Beautiful UI

**特性**　面向 AI 产品的可复制组件，展示思考状态、流式文字、工具调用、任务列表和人工审批卡片。能直观看到一次 AI 任务在不同阶段如何呈现。 [Beautiful UI 组件演示](https://www.beautifului.dev/)

**适合**　AI 助手、研究工具或自动化工作台。比如在助手准备执行某项操作时，先用审批卡片展示具体动作，等用户选择是否继续，再由应用处理请求。

### 19 OpenUI · Vercel Eve 示例

**特性**　生成式界面的集成示例。用 OpenUI 渲染 Vercel Eve 智能体会话里的结构化输出，让回复可以出现可操作的表单、表格、图表或卡片。官方文档展示了如何连接会话流和组件库。 [Vercel Eve 集成文档](https://www.openui.com/docs/build-agents/frameworks/vercel-eve)

**适合**　已经有智能体，想让它直接在对话里提供操作界面。比如让行程助手生成一张可调整日期的表单。可以先用示例理解接入流程，再根据自己的智能体和组件需求改造。

### 20 Lucian UX/UI Prompt

**特性**　提供能实际操作的界面和动画示例。可以复制源码，或复制包含完整代码和改造指令的提示词，让 AI 按现有框架、样式与主题接入。 [Lucian UX/UI Prompt 示例库](https://lucianlabs.dev/uxui-prompt/)

**适合**　做 Vibe Coding 时已经知道想要哪种交互，却很难只靠文字讲清楚。比如先亲手试一遍图片对比滑块，再把对应提示词交给 AI，要求它保留页面原来的数据、键盘操作与颜色规范。

## 五、设计参考、配色与字体

### 21 SearchSystem

**特性**　由设计师策展的视觉参考档案，涵盖品牌、排版、标志、印刷物和网站。索引可以按品牌或设计类别浏览。 [SearchSystem 档案](https://searchsystem.co/) · [分类索引](https://searchsystem.co/index)

**适合**　还在确定网页气质的时候。比如为一个杂志风网站同时找封面、文字排版和网页案例，把喜欢的标题字重、网格和留白写成自己的设计要求。

### 22 Designeer

**特性**　人工整理的设计导航，包含灵感网站、可复用资源、设计工具与设计师作品集。资源目录涵盖组件、图标、字体、配色、动效和 3D。 [Designeer 官网](https://designeer.xyz/) · [资源目录](https://designeer.xyz/resources)

**适合**　已经知道要找什么类型的素材，想多看几个候选。比如给产品首页找首屏动效，先浏览动效相关资源，再去原站查看演示和接入条件。

### 23 Radix Colors · 自定义配色

**特性**　输入参考颜色，生成 12 级 UI 色阶以及透明度变体，可复制为 CSS。通过浅色和深色切换分别生成对应色阶。 [配色生成器](https://www.radix-ui.com/colors/custom?accent-light=F9AF2F) · [自定义色阶说明](https://www.radix-ui.com/colors/docs/overview/custom-palettes)

**适合**　已有品牌主色，正在为背景、边框、悬停和强调文字分配颜色。可以先把生成的色阶用到按钮与表单上，再检查实际文字和背景的对比度。

### 24 Anyway.Fonts

**特性**　在浏览器里读取已安装的字体，支持中文样张、并排或叠加比较，以及缺字检测。需要授权读取本机字体，官网列出的支持环境包括桌面 Chrome 和 Edge。 [Anyway.Fonts 字体预览](https://anyway.fm/fonts/)

**适合**　做中文官网、海报或文章页时，用最终文案试字体。把产品名称、人名和可能出现的生僻字一起放进去，再决定标题和正文分别用什么字体。

## 标准使用方法

1. **确定视觉方向。** 找一个喜欢的参考网站，写下具体喜欢的地方，比如留白多、标题用衬线字体、主要按钮颜色突出。
2. **挑选需要的组件。** 先用一套基础组件搭好主要流程，再选择图标、插画或动效。先把一个真实页面做出来，就能看出它们搭不搭。
3. **写进 `DESIGN.md`。** 记录选定的组件来源、颜色、字体和使用规则。比如「所有表单用同一套输入框，保存反馈用短暂通知，背景动效只出现在首页」。后续让 AI 做新页面时，把这份文件一起给它。
