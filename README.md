# madoka-journal · 银之庭手记

《魔女之夜的廻天》观影全记录（lym观影旅程补充版），单文件自包含 HTML。

- **在线预览**：<https://mysteriouslight555.github.io/madoka-journal/>
- 入口页面：[index.html](index.html)
- 内容来源：`C:\Users\Liu Yaming\Downloads\Codex V2.1 银之庭手记 · lym观影旅程补充版.html`

## 追番手帐（anime/）

基于 Bangumi 收藏导出的个人追番数据页：口味标签挖掘、与大众评分分歧、制作公司好感度、追番节奏、长评墙。

- **在线访问**：<https://mysteriouslight555.github.io/madoka-journal/anime/>
- 结构：`anime/index.html`（页面与逻辑）+ `anime/data.js`（数据，由 CSV 编译）
- 页内「数据管理」支持直接拖入 Bangumi 导出的 CSV 热更新（本机生效），并可导出 `data.js` / CSV

### 更新追番数据

1. 在 bgm.tv 导出收藏 CSV（标题行需包含「中文 / 状态」等列）
2. 二选一：
   - **在线全站更新**：`python3 tools/build.py <csv>` 重新生成 `anime/data.js`（或直接在页面「数据管理 → 导出 data.js」），覆盖仓库中的 `anime/data.js` 后 push
   - **仅本机预览**：打开页面 → 右上角「数据管理」→ 拖入 CSV，立即生效（存在浏览器本地）

## 托管说明

- **GitHub Pages**（本仓库）：push 后自动构建，1-2 分钟生效，无需手动操作
- **Gitee**（mysterious-light/madoka-journal）：同步备份。Gitee Pages 服务已于 2024 年下线，不再提供预览

## 更新流程

1. 用新版 HTML 覆盖本目录的 `index.html`
2. `git add index.html && git commit -m "update: ..." && git push github master && git push origin master`
3. GitHub Pages 自动重新构建，稍等 1-2 分钟网址即更新
