# 世界解构局 · 六图剖解 Skill

将城市、跨境电商、AI 和日常系统做成六张独立剖解图，附可复制的小红书文案与事实核查资料。

## 本机使用

把仓库内完整的 `world-cutaway` 文件夹复制到目标项目的 `.agents/skills/`。在该项目打开 Codex，输入：

> $world-cutaway 做一期广州海珠区，从日常出行切入，先交付审稿版。

另两个入口：

- `$world-cutaway` 做一期欧盟跨境小包，先核对现行规则，再用六图解释一票货。
- `$world-cutaway` 找一个近期 AI 产品更新，拆一个读者可验证的使用机制。

完整运行需要网络检索、图像生成与文件写入能力。仅做选题、策划或文案时，可按请求交付对应部分。正式交付的验收脚本使用 Python 3 和 Pillow，可用 `python -m pip install Pillow` 安装依赖。

## 上传到 GitHub

1. 在 GitHub 创建空仓库，例如 `world-cutaway-skill`，按需要选择公开或私有。用命令行上传时，新仓库先不要初始化 README、License 或 .gitignore。
2. 解压发布包，进入包含本 README 和 `world-cutaway/` 的目录。用 PowerShell 执行，替换 `YOUR-NAME` 为你的 GitHub 用户名。

```powershell
git init -b main
git add README.md world-cutaway
git diff --cached --stat
git commit -m "Add world-cutaway skill"
git remote add origin https://github.com/YOUR-NAME/world-cutaway-skill.git
git push -u origin main
```

3. 在 GitHub 打开 `world-cutaway/SKILL.md`，确认目录结构完整。也可在 GitHub 网页使用 **Add file → Upload files** 上传解压后的内容，保持目录层级。
4. 分享仓库地址。只上传本发布包内的文件。示例均为文本，个人桌面文件、账号、项目历史和参考原图留在本地。

- [完整执行说明](world-cutaway/references/workflow.md)
- [交付模板](world-cutaway/references/templates.md)
- [GitHub 官方上传说明](https://docs.github.com/en/repositories/creating-and-managing-repositories/adding-locally-hosted-code-to-github)
- [Codex Skill 文档](https://developers.openai.com/codex/skills)

