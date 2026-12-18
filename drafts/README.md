# drafts/

- 未发布的设计草稿：不在站点导航里，不会被构建进站点；线上手册以 `docs/` 目录下已发布的页面为准。
- 部分草稿含有会触发 CI sensitive-check（`.github/workflows/ci.yml`）的内容（如内部镜像仓库路径），移入 `docs/` 发布前必须先改写，否则会被拦截。
