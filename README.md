# 世界解构局 · 六图剖解 Skill

**把熟悉的城市、商品和技术画成看得懂的剖面图。** 一次交付六张独立竖图、可复制的小红书文案，以及能回查的事实来源。

[看海珠区完整样例](examples/guangzhou-haizhu/) · [读执行说明](world-cutaway/references/workflow.md) · [查看交付模板](world-cutaway/references/templates.md)

## 成品示例 · 把广州海珠区剖解

从全区空间关系切入，继续看不同生活场景、出行节点和游览选择。插画采用概念剖面，真实地址和到访信息见样例文案及核查资料。

[![广州海珠区六图预览](examples/guangzhou-haizhu/preview.png)](examples/guangzhou-haizhu/)

[六张独立原图](examples/guangzhou-haizhu/images/) · [发布标题、正文和标签](examples/guangzhou-haizhu/caption.md) · [事实核查](examples/guangzhou-haizhu/sources.md)

## 可以做什么

| 领域 | 适合剖解的问题 |
| --- | --- |
| 城市分区 | 广州海珠怎么逛？广州塔、琶洲和湿地该怎么选？ |
| 跨境电商 | 一票货从仓库到买家，要经过哪些环节？关税、运费和服务费怎么分？ |
| AI 产品 | 交互式世界模型接到一句提示后，用户能观察和测试什么？ |
| 日常系统 | 一座地铁站中，站厅、站台和换乘动线如何配合？ |

每期从一个读者会搜索的问题出发，做事实核查和六页策划。封面采用「把{对象}剖解」，后五张分别解释一个问题。成品包含六张独立的 3:4 PNG、小红书标题（含标点最多 20 字）、600—800 字正文和 5—8 个标签，另附选题依据、来源、预览和生成日志。

## 三步在 Codex 里使用

1. 在仓库顶部点 **Code → Download ZIP**，解压。
2. 将其中的 **world-cutaway** 文件夹复制到你的 Codex 项目下的 **.agents/skills/**，确认路径是 `.agents/skills/world-cutaway/SKILL.md`。
3. 用 Codex 打开该项目，输入下面这条请求。

> $world-cutaway 做一期广州海珠区，从周末出行切入，先交审稿版。六张独立剖解图，附小红书文案和可核对的来源。

做整期需要能搜索网页、调用生图工具和写入文件。也可以先运行选题、策划或文案单项。需要周期运行时，先完成一期试交付，再在有相应权限的环境设置排程。 [排程范例](world-cutaway/references/workflow.md#定时运行范例)

## 仓库里有什么

| 位置 | 用途 |
| --- | --- |
| [world-cutaway/SKILL.md](world-cutaway/SKILL.md) | Skill 入口和制作要求 |
| [执行说明](world-cutaway/references/workflow.md) | 选题、核查、逐图生成、打包和排程 |
| [交付模板](world-cutaway/references/templates.md) | 文案、策划、来源和日志的格式 |
| [验收脚本](world-cutaway/scripts/validate_delivery.py) | 用 Python 3 和 Pillow 检查六张图及文案规格 |
| [海珠区样例](examples/guangzhou-haizhu/) | 六张原图、整组预览、可复制文案和事实来源 |
