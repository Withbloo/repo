# Withbloo Repo

个人 iOS 越狱插件源，支持 Sileo / Zebra。

## 添加源

在 Sileo 或 Zebra 中添加：

```text
https://withbloo.github.io/repo/
```

## 发布插件

1. 把 `.deb` 文件放进 `debs/` 文件夹。
2. 提交并推送到 `main` 分支。
3. GitHub Actions 会自动重新生成 `Packages`、`Packages.gz` 和 `Packages.bz2` 索引。

架构说明：

- Rootful：`iphoneos-arm`
- Rootless：`iphoneos-arm64`
- RootHide：`iphoneos-arm64e`

请只分发自己开发或有权分发的插件。
