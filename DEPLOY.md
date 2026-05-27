# 燃动训练 PWA - 免费部署指南

> **0 元永久托管**，媳妇手机打开链接就能用，还能安装到桌面像原生 App。

---

## 你需要准备

- 一个 GitHub 账号（[github.com](https://github.com) 免费注册，2 分钟）

---

## 第 1 步：创建 GitHub 仓库

1. 登录 GitHub，点击右上角 **「+」→「New repository」**
2. 仓库名填 `fitness-app`（或任意名）
3. 选 **Public**（公开，免费）
4. **不要**勾选任何初始化选项（README 等）
5. 点 **「Create repository」**

```
┌─────────────────────────────────────────┐
│  Create a new repository                 │
│                                          │
│  Repository name: fitness-app            │
│  ○ Public   ● Private                    │
│                                          │
│  ☐ Add a README file                     │
│  ☐ Add .gitignore                        │
│  ☐ Choose a license                      │
│                                          │
│        [ Create repository ]             │
└─────────────────────────────────────────┘
```

---

## 第 2 步：上传项目文件

创建后会跳转到「空仓库」页面，你会看到一段命令行指令。**什么都不用改**，直接在我们的项目文件夹里操作：

打开 **PowerShell**（Win+R → 输入 `powershell` → 回车），逐条复制粘贴：

```powershell
# 1. 进入项目目录
cd "C:\Users\宋阳\WorkBuddy\2026-05-27-11-43-22\fitness-pwa"

# 2. 初始化 Git
git init
git add .
git commit -m "燃动训练 PWA v1.0"

# 3. 连接你的仓库（把下面的 YOU 换成你的 GitHub 用户名）
git remote add origin https://github.com/YOU/fitness-app.git

# 4. 推送到 GitHub
git branch -M main
git push -u origin main
```

> 推送时会弹出 GitHub 登录框，正常登录即可。

---

## 第 3 步：开启 GitHub Pages

1. 打开你的仓库页面 → 顶部 **「Settings」** 标签
2. 左侧菜单 → **「Pages」**
3. 「Branch」下拉选 `main`，目录选 `/ (root)`
4. 点击 **「Save」**
5. 等待 30 秒，页面刷新后会显示：

```
✅ Your site is live at https://YOU.github.io/fitness-app/
```

---

## 第 4 步：媳妇手机打开

1. 把链接 `https://YOU.github.io/fitness-app/` 发给媳妇（微信发过去就行）
2. **Safari 浏览器**打开链接（iOS）或 **Chrome** 打开（安卓）
3. 会自动弹出 **「添加到主屏幕」** 提示条
4. 点击添加 → 桌面出现 🏋️ 燃动训练图标

```
媳妇手机桌面：
┌──────┐  ┌──────┐  ┌──────┐  ┌──────┐
│ 微信  │  │ 淘宝  │  │ 抖音  │  │🏋️燃动│
│      │  │      │  │      │  │ 训练  │
└──────┘  └──────┘  └──────┘  └──────┘
                                ↑ 原生体验！
```

---

## 🎉 完成！

以后想改训练内容：

1. 修改 `fitness-pwa/index.html` 里的内容
2. 运行：
```powershell
cd "C:\Users\宋阳\WorkBuddy\2026-05-27-11-43-22\fitness-pwa"
git add .; git commit -m "更新内容"; git push
```
3. 媳妇那边刷新页面就能看到新内容（或等 1-2 分钟 GitHub 自动部署）

---

## 常见问题

**Q: 没有弹出「添加到主屏幕」提示？**
- iOS: 必须用 Safari 打开（微信内打开不行）
- 安卓: 用 Chrome 打开，点右上角 ⋮ → 添加到主屏幕
- 手动添加也行：Safari → 底部分享按钮 → 添加到主屏幕

**Q: 修改内容后手机上没变化？**
- 彻底关闭 App 重新打开
- 或者在 Safari 中打开，刷新后再添加一次

**Q: GitHub Pages 有流量限制吗？**
- 每月 100GB 带宽，个人使用完全够用

**Q: 数据会不会丢？**
- 所有训练数据存在手机本地（localStorage），换了手机会丢失
- 后续可以加云同步功能（同样是免费的）
