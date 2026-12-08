# NiceRF Knowledge Base — Public Documentation

本仓库仅存放 **NiceRF 知识库**（`https://nicerf.com/wiki/`）对外公开的正式文档与配图，不包含网站前端代码、构建脚本或内部资料。

## 目录结构

- `docs/zh/`：中文文档（选型指南、产品文档、天线与配套、故障排查、技术教程、下载说明）
- `docs/en/`：英文文档（与 `docs/zh/` 路径一一对应，支持在后台中英文双栏并排编辑）
- `media/`：文档配图（发布后映射到 `/wiki/media/`）

## 如何参与修改

- **内部编辑人员**：请登录知识库后台 https://wiki-admin.nicerf.com/ （Sveltia CMS 富文本编辑器），无需手写 Markdown 或手动操作 Git，保存并提交审核后系统会自动创建 Pull Request。
- **外部开发者与用户**：
  - 点击知识库任意公开文档页右侧的 **编辑此页 / Edit page** 直接在线修改并提交 Pull Request；
  - 或点击 **反馈问题 / Report issue** 报告参数勘误、断链或内容建议。

所有修改均需经仓库管理员在 Pull Request 中核对差异（Diff）并批准合并后，才会同步发布到正式知识库。详见 [CONTRIBUTING.md](CONTRIBUTING.md)。
