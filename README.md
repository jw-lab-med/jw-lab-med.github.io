# Jiawen Yao — Personal academic website


## 使用

需要 Node.js 22+ 和 pnpm。

```powershell
pnpm.cmd install --frozen-lockfile
pnpm.cmd dev
pnpm.cmd build
pnpm.cmd verify
```

构建结果在 `dist/`，可整体部署到 `utayao.github.io`。新增主页由 Astro 构建；原站文章、项目、论文详情和附件保存在 `public/`，沿用原 URL 和详情页样式。当前只完成本地移植，未向 GitHub 推送或发布。

已提供 `.github/workflows/deploy.yml`。将本项目上传到目标仓库后，在仓库 Settings → Pages 中将 Source 设为 GitHub Actions，即可通过该工作流部署。该配置面向根域名 `utayao.github.io`。

## 内容维护

- `src/data/profile.json`：简介、教育、论文、动态及原站链接。
- `src/pages/index.astro`：主页结构、研究概述和论文展示。
- `src/pages/people.astro`：团队成员预留页面，入口为导航栏 People；待提供成员信息后，可在此添加头像、姓名、角色和研究方向。
- `src/styles/global.css`：参考站布局及医学主题配色。
- `public/`：原站的详情页面、图片和附件。

原内容按来源保留，职位和动态并未推断更新。原主页最新动态为 2023 年。11 篇精选论文全部保留；完整论文目录见 `/publication/`。论文提供 BibTeX 文件链接。原站将 Nature 的相关评论文章标成 Code，新主页已将该链接标签改为 Commentary。

导入脚本 `scripts/import-original.py` 从工作区 `website/` Git 仓库读取原站数据，避免 Windows 无法检出 `authors/et-al./` 的问题；此路径规范为 `authors/et-al/`。

设计参考：SMILE 仓库中的全局样式、布局和 ResearchVisual 图形。内容与图片来源：utayao.github.io 仓库。

