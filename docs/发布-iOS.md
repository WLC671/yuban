# 语伴 2.1 · iOS 构建、签名与上架指南

> 适用对象：需要在 macOS + Xcode 上编译、签名并上架 App Store 的开发者。
> 本机（Windows）已生成完整 Xcode 工程骨架，**编译签名必须在 Mac 上完成**。

## 0. 前置条件

| 项 | 要求 |
|---|---|
| 硬件 | 一台 Mac（或云 Mac / 远程构建服务） |
| Xcode | 15+（建议最新稳定版） |
| CocoaPods | `sudo gem install cocoapods` |
| Node.js | 18+（用于以后重新 `cap sync` 时同步网页资源） |
| Apple Developer | 已付费账号（$99/年），用于真机调试与上架 |

## 1. 工程位置与结构

```
mobile/
├── capacitor.config.json          # appId: com.yuban.lingopal, appName: 语伴
├── www/
│   ├── index.html                 # 语伴 2.1 全部课程 + 内嵌字体（约 37MB）
│   └── audio/                     # 5002 段发音 mp3
└── ios/                           # ← 本次生成的 Xcode 工程
    └── App/
        ├── App.xcodeproj
        ├── App.xcworkspace        # 用这个打开（不要用 .xcodeproj）
        ├── Podfile
        └── App/
            ├── AppDelegate.swift
            ├── Info.plist         # DisplayName 已设为「语伴」
            ├── Assets.xcassets/AppIcon.appiconset/AppIcon-512@2x.png  # 1024 图标
            └── public/            # 网页资源已同步到这里（index.html + audio/）
```

版本信息已写入工程：`MARKETING_VERSION = 2.1`、`CURRENT_PROJECT_VERSION = 9`（与 Android versionCode 对齐，每次发版递增）。

## 2. 编译步骤（在 Mac 上）

```bash
cd mobile/ios/App
pod install                    # 首次，安装 Capacitor 依赖
open App.xcworkspace           # 用 workspace 打开工程
```

在 Xcode 里：
1. 选中 `App` target → **Signing & Capabilities**，勾选 *Automatically manage signing*，选择你的 **Team**。
2. 确认 **Bundle Identifier** 为 `com.yuban.lingopal`（如需改成自己的域名，改 `capacitor.config.json` 的 `appId` 后重跑 `npx cap sync ios`）。
3. 选一台真机或模拟器运行调试。

> 本地 `file://` 未用；Capacitor 通过 `capacitor://` scheme 加载本地资源，纯离线、无网络权限依赖，无需配置 ATS 例外。

## 3. 导出签名 .ipa（Archive）

1. 顶部设备选择 **Any iOS Device (arm64)**。
2. 菜单 **Product → Archive**。
3. 在 Organizer 里选刚生成的 Archive → **Distribute App → App Store Connect → Upload**（或 Export 出 `.ipa` 手动传）。
4. 首次需配置证书与描述文件（Xcode 自动管理即可）。

## 4. App Store Connect 上架

1. 登录 <https://appstoreconnect.apple.com> → **我的 App → 新建 App**，Bundle ID 选 `com.yuban.lingopal`。
2. 填名称「语伴」、副标题、类别（教育）、年龄分级（4+）、隐私政策 URL、技术支持 URL。
3. **App 隐私**：本应用**完全离线、不采集任何用户数据、不上传任何信息**，隐私问答全选「不收集」即可。
4. 上传 1024×1024 的应用图标（已在工程内）与至少一张 6.7 寸/6.5 寸截图（可直接截 App 运行界面）。
5. 提交审核，并选择自动发布或手动发布。

## 5. 审核注意点（离线教育类，障碍很小）

- 无账号系统、无内购、无广告、无联网 → 审核通常很顺畅。
- 若审核问及「为何无登录/无网络」，在备注里说明：纯离线学习工具，进度存本机（WebView localStorage），可通过应用内「导出存档码」跨设备迁移。
- 存档位置：iOS 上 localStorage 存在 WKWebView 的本地存储里，**覆盖更新 App（版本号递增 + 同一 Bundle ID + 同一签名 Team）会自动保留数据**，无需额外处理。

## 6. 升级不丢数据（iOS）

- 同一 Bundle ID + 同一 Team 签名 + `MARKETING_VERSION/CURRENT_PROJECT_VERSION` 递增，用户通过 App Store 覆盖安装即可，WKWebView 的 localStorage 数据完整保留。
- 不要在审核包里改 Bundle ID 或换签名账号，否则会被视为新 App，数据无法迁移。

## 7. 常见坑

- **图标**：工程里的是由 512 源图放大到 1024 的占位图。上架前建议用原始矢量图重新导出 1024×1024 不透明 PNG（App Store 强制要求无 alpha 通道）。
- **`pod install` 失败**：先确认 Xcode Command Line Tools 已选对（`xcode-select -p`），Ruby/CocoaPods 版本够新。
- **网页资源没更新**：改了 `mobile/www` 后，在 `mobile/` 下执行 `npx cap sync ios` 再重新 Archive，即可把新 `index.html` 和 `audio/` 打进去。
