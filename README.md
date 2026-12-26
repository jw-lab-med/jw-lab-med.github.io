# Jiawen Yao — Personal academic website

依据 [SMILE Lab 主页](https://github.com/uta-smile/uta-smile.github.io) 当前 Astro 版本的布局制作，内容移植自 [Jiawen Yao 原主页](https://utayao.github.io/)。主色改为医学 AI 主题的深青绿、薄荷绿和暖铜色，保留英文内容。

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

## 论文目录维护（Scholar 导入后）

- `src/data/publications.json`：完整目录的数据源，顶部 Publications 指向 `/publications/`，支持搜索、年份和类型筛选。
- 首页 Recent publications 自动从该文件选取最近五篇非专利记录。新增论文后无需再编辑 `recent` HTML。
- 首页精选论文仍由 `src/data/profile.json` 的 `publications` 数组维护，可独立挑选。
- `src/data/scholar.json`：本次 Scholar 公开列表快照，66 条来源记录去重为 65 条；其中包含专利和预印本。作者和期刊缩写保留来源形式。
- 原 `/publication/` 目录与详情页继续保留，新目录底部有入口。

### 添加团队成员

编辑 `src/data/people.json` 中的 `members` 数组，把一个空记录替换为：

```json
{
  "name": "Zhang San",
  "role": "PhD Student",
  "photo": "/images/people/zhang-san.jpg",
  "interests": ["Medical Imaging", "Machine Learning"],
  "website": "https://example.com",
  "email": "zhangsan@example.com"
}
```

以上为格式示例，请替换为真实信息。照片放在 `public/images/people/`，推荐至少 480×360 像素，卡片以 4:3 居中裁切。数据里的照片路径不含 `public`。照片留空会使用通用头像，主页和邮箱留空则不显示对应按钮。

复制记录即可增加成员，删除空记录可减少占位卡片，数组顺序就是展示顺序。JSON 记录之间需要逗号。保存后本地预览自动更新。

`alumni` 数组用于往届成员，记录格式为 `{"name":"姓名","years":"2022–2026","destination":"去向","website":""}`。没有记录时显示预留提示。
