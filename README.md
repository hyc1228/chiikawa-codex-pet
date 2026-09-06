# Chikawa Codex Parts

An unofficial, fan-made Codex desktop pet collection featuring **Chiikawa**, **Usagi**, and **Hachiware**. Download one character or install the complete three-character set. Beyond Codex, the same pets can also watch **Claude Code, Cursor, and more** via the open-source agent-pet project — see [Use Beyond Codex with agent-pet](#use-beyond-codex-with-agent-pet--通过-agent-pet-在其他-ai-工具中使用).

一套非官方的 Codex 桌宠合集，包含 **吉伊（Chiikawa）**、**乌萨奇（Usagi）** 和 **小八（Hachiware）**。你可以只下载一个角色，也可以一次安装三个角色。除 Codex 外，这些桌宠还可以通过开源项目 agent-pet 监控 **Claude Code、Cursor 等更多 AI 工具**——详见 [通过 agent-pet 在其他 AI 工具中使用](#use-beyond-codex-with-agent-pet--通过-agent-pet-在其他-ai-工具中使用)。

<p align="center">
  <a href="downloads/chikawa-codex-parts-all.zip?raw=1"><strong>Download all three / 下载全部三个角色</strong></a>
</p>

## Choose a Character / 选择角色

| Character / 角色 | Package / 包含内容 | Download / 下载 |
| --- | --- | --- |
| Chiikawa / 吉伊 | `chiikawa/pet.json` + `spritesheet.webp` | [Download Chiikawa / 下载吉伊](downloads/chikawa-codex-parts-chiikawa.zip?raw=1) |
| Usagi / 乌萨奇 | `usagi/pet.json` + `spritesheet.webp` | [Download Usagi / 下载乌萨奇](downloads/chikawa-codex-parts-usagi.zip?raw=1) |
| Hachiware / 小八 | `hachiware/pet.json` + `spritesheet.webp` | [Download Hachiware / 下载小八](downloads/chikawa-codex-parts-hachiware.zip?raw=1) |
| All three / 全部三个 | All character folders / 三个角色文件夹 | [Download all / 下载全部](downloads/chikawa-codex-parts-all.zip?raw=1) |

## Install with Codex / 让 Codex 帮你安装

Copy the prompt below to Codex. Replace `chiikawa` with `usagi` or `hachiware` when you want a different character.

把下面整段话发给 Codex。如果想安装其他角色，把 `chiikawa` 改成 `usagi` 或 `hachiware`。

```text
请从公开仓库 https://github.com/hyc1228/chiikawa-codex-pet 下载并安装角色 chiikawa。只读取该角色目录中的 pet.json 和 spritesheet.webp，把它们放到 ~/.codex/pets/chiikawa/。保留 spriteVersionNumber 2，不修改其他桌宠。完成后告诉我重新启动 Codex，并在桌宠设置中选择 Chiikawa。
```

To install all three, send this prompt to Codex:

如果想一次安装三个角色，把下面这段话发给 Codex：

```text
请从公开仓库 https://github.com/hyc1228/chiikawa-codex-pet 下载并安装 chiikawa、usagi 和 hachiware 三个角色。每个角色只使用自己目录中的 pet.json 和 spritesheet.webp，并分别放到 ~/.codex/pets/chiikawa/、~/.codex/pets/usagi/ 和 ~/.codex/pets/hachiware/。保留 spriteVersionNumber 2，不修改其他桌宠。完成后告诉我重新启动 Codex，并在桌宠设置中选择角色。
```

## Manual Installation / 手动安装

1. Download one character package or the complete package above. / 下载上方的单角色包或完整套装。
2. Quit Codex completely. / 完全退出 Codex。
3. Unzip the package. / 解压下载包。
4. Copy the character folder into `~/.codex/pets/`. / 将角色文件夹复制到 `~/.codex/pets/`。
5. Reopen Codex and select the character in the desktop pet settings. / 重新打开 Codex，并在桌宠设置中选择角色。

If a folder with the same name already exists, rename it as a backup before copying the new version.

如果目标位置已经存在同名文件夹，建议先将旧文件夹改名备份，再复制新版本。

## Use Beyond Codex with agent-pet / 通过 agent-pet 在其他 AI 工具中使用

These pets are no longer Codex-only. With the open-source [agent-pet](https://github.com/xiangking/agent-pet) project (a cross-platform Tauri desktop pet), the same characters can live on your desktop and react to **Claude Code, Codex CLI, Cursor IDE, opencode, OpenClaw, Hermes Agent, and Antigravity** — thinking, running tools, succeeding, failing, and waiting for your input.

这些桌宠不再只属于 Codex。借助开源项目 [agent-pet](https://github.com/xiangking/agent-pet)（跨平台的 Tauri 桌宠应用），同样的角色可以常驻桌面，并对 **Claude Code、Codex CLI、Cursor IDE、opencode、OpenClaw、Hermes Agent、Antigravity** 的工作状态做出反应——思考、跑工具、成功、失败、等待确认都有对应动作。

Upstream agent-pet currently only accepts v1 sprite sheets (8×9 grid, 1536×1872). The characters in this repository use the newer Codex v2 format (8×11 grid, 1536×2288, with 16 mouse-look directions), so this repository ships ready-to-apply patches in [`patches/agent-pet/`](patches/agent-pet/):

上游 agent-pet 目前只接受 v1 精灵图（8×9 网格，1536×1872）。本仓库的角色使用更新的 Codex v2 格式（8×11 网格，1536×2288，含 16 个视线方向），因此仓库在 [`patches/agent-pet/`](patches/agent-pet/) 中提供了可直接应用的补丁：

| Patch / 补丁 | Purpose / 作用 | Required / 是否必需 |
| --- | --- | --- |
| `0001-support-v2-spritesheets.patch` | Accept v2 (8×11) sprite sheets in the renderer and validator / 让渲染器和校验器接受 v2（8×11）精灵图 | Yes / 必需 |
| `0002-add-cursor-monitor.patch` | Add a Cursor IDE live source (polls Cursor's session database via bundled SQLite) / 新增 Cursor IDE 监控源（通过内嵌 SQLite 轮询 Cursor 的会话数据库） | Optional / 可选 |
| `0003-monitor-robustness.patch` | Keep the Claude Code monitor alive when session logs contain non-UTF-8 bytes, and log the reason whenever a sprite sheet is rejected / 会话日志含非 UTF-8 字节时 Claude Code 监控不再罢工，并在精灵图被拒时输出具体原因 | Recommended / 推荐 |
| `0004-pet-behavior.patch` | Codex-style pet feel: dragging the pet plays the drag-sway rows (direction-aware, e.g. Chiikawa's crying sway), and the working pose is held long enough to bridge gaps between agent events so the pet visibly "thinks" through a turn / 还原 Codex 桌宠手感：拖拽时按方向播放摇摆行（如吉伊的哭哭摇摆），并延长工作姿势保持时间，让宠物在 agent 思考期间持续呈现思考状态 | Recommended / 推荐 |

Apply the patches in numeric order. / 请按编号顺序应用补丁。

### Let your AI install it / 让你的 AI 帮你安装

Send this prompt to Claude Code (or any coding agent). Prerequisites: Node.js 18+ and Rust with platform build tools.

把下面这段话发给 Claude Code（或任意编程 agent）。前置要求：Node.js 18+、Rust 及所在平台的构建工具。

```text
请帮我安装 agent-pet 桌宠并使用 chiikawa-codex-pet 的角色：
1. 克隆 https://github.com/xiangking/agent-pet 和 https://github.com/hyc1228/chiikawa-codex-pet。
2. 在 agent-pet 目录中按编号顺序 git apply 应用 chiikawa-codex-pet/patches/agent-pet/ 下的
   0001、0002、0003、0004 四个 .patch 文件。
3. 把 chiikawa、usagi、hachiware 三个角色文件夹（各含 pet.json 和 spritesheet.webp）
   复制到 agent-pet 仓库根目录的 pets/ 文件夹里（内置宠物目录，任何方式启动都能找到）。
   注意：不要放到 %APPDATA%，如果你运行在沙箱/打包应用里，写 AppData 会被虚拟化重定向，
   用户自己启动 agent-pet 时会看不到这些文件。
4. 运行 npm install 和 npm run tauri build 完成编译。
5. 启动编译出的 agent-pet，在设置中选择角色，并打开需要监控的 AI 工具开关。
6. 最后提醒用户亲自用文件资源管理器打开 agent-pet 仓库的 pets/ 目录，
   确认三个角色文件夹和其中的文件真实存在。
```

### Manual steps / 手动步骤

```bash
git clone https://github.com/xiangking/agent-pet.git
git clone https://github.com/hyc1228/chiikawa-codex-pet.git
cd agent-pet
git apply ../chiikawa-codex-pet/patches/agent-pet/0001-support-v2-spritesheets.patch
git apply ../chiikawa-codex-pet/patches/agent-pet/0002-add-cursor-monitor.patch
git apply ../chiikawa-codex-pet/patches/agent-pet/0003-monitor-robustness.patch
git apply ../chiikawa-codex-pet/patches/agent-pet/0004-pet-behavior.patch
cp -r ../chiikawa-codex-pet/chiikawa ../chiikawa-codex-pet/usagi ../chiikawa-codex-pet/hachiware pets/
npm install
npm run tauri build
```

Copying the character folders into agent-pet's own `pets/` folder (the built-in pets directory) is the most reliable option — it works no matter how the app is launched. The per-user directory (`%APPDATA%\agent-pet\pets\` on Windows, `~/Library/Application Support/agent-pet/pets/` on macOS, `~/.config/agent-pet/pets/` on Linux) also works, but see the troubleshooting note below if you install with an AI assistant. The pets in `~/.codex/pets/` and agent-pet's directories are independent copies — Codex keeps working untouched.

把角色文件夹复制进 agent-pet 仓库自己的 `pets/` 文件夹（内置宠物目录）是最稳妥的方式——无论应用以什么方式启动都能找到。用户级目录（Windows 为 `%APPDATA%\agent-pet\pets\`，macOS 为 `~/Library/Application Support/agent-pet/pets/`，Linux 为 `~/.config/agent-pet/pets/`）同样可用，但如果你是让 AI 助手代装的，请务必阅读下方的常见问题。`~/.codex/pets/` 与 agent-pet 目录中的宠物互为独立副本，Codex 侧不受任何影响。

### Troubleshooting / 常见问题

**Pets vanish when agent-pet auto-starts or is launched manually, even though your AI assistant says it installed them / 让 AI 助手装好后，自己启动（或开机自启）agent-pet 却看不到角色**

If you asked an AI coding assistant (Claude Code in the packaged Claude desktop app, or similar) to copy the pets into `%APPDATA%\agent-pet\pets\`, Windows may have silently redirected those writes into the AI app's own sandbox (MSIX AppData virtualization). The files then only exist for processes started by the AI app — agent-pet launched by you or by Windows startup sees an empty folder. Fix: put the character folders into agent-pet's own `pets/` folder inside the repository instead, or open `%APPDATA%\agent-pet\pets\` in File Explorer yourself and verify the files are really there (if the folder looks empty, copy the files in manually).

如果你让 AI 编程助手（例如打包版 Claude 桌面应用里的 Claude Code）把角色复制到 `%APPDATA%\agent-pet\pets\`，Windows 可能把这些写入悄悄重定向进了 AI 应用自己的沙箱（MSIX AppData 虚拟化）。结果是这些文件只有 AI 应用启动的进程才看得见——你自己双击或开机自启的 agent-pet 看到的是空目录。解决办法：改为把角色文件夹放进 agent-pet 仓库自己的 `pets/` 文件夹；或亲自用文件资源管理器打开 `%APPDATA%\agent-pet\pets\` 确认文件真实存在（如果看起来是空的，就手动把文件复制进去）。

**Characters listed as "missing or invalid sprite sheet" / 角色显示"精灵图缺失或无效"**

Patch `0001-support-v2-spritesheets.patch` was not applied before building — upstream agent-pet rejects the v2 (8×11) sheets used here. Apply the patch and rebuild.

编译前没有应用 `0001-support-v2-spritesheets.patch`——上游 agent-pet 会拒绝本仓库使用的 v2（8×11）精灵图。应用补丁后重新编译即可。

**The pet stops reacting to Claude Code / 宠物对 Claude Code 没有反应**

Claude Code session logs occasionally contain non-UTF-8 bytes, which crash the monitor's polling loop in upstream agent-pet. Patch `0003-monitor-robustness.patch` fixes this.

Claude Code 的会话日志偶尔包含非 UTF-8 字节，会让上游 agent-pet 的监控轮询持续失败。`0003-monitor-robustness.patch` 修复了这个问题。

## Character Showcase / 角色展示

Each character is shown in two parts: the key-frame overview comes first, followed by the animated action preview. The GIFs use the real Codex sprite frames and play at a relaxed speed.

每个角色都分成两部分展示：先放关键帧总览，再放动作动图。动图直接使用 Codex 中的正式精灵帧，并采用较舒缓的播放节奏。

### Chiikawa / 吉伊

#### Key Frames / 关键帧

![Chiikawa Codex desktop pet key frames](assets/previews/chiikawa.png)

#### Animated Actions / 动作动图

![Chiikawa animated Codex pet actions](assets/animations/chiikawa-actions.gif)

### Usagi / 乌萨奇

#### Key Frames / 关键帧

![Usagi Codex desktop pet key frames](assets/previews/usagi.png)

#### Animated Actions / 动作动图

![Usagi animated Codex pet actions](assets/animations/usagi-actions.gif)

### Hachiware / 小八

#### Key Frames / 关键帧

![Hachiware Codex desktop pet key frames](assets/previews/hachiware.png)

#### Animated Actions / 动作动图

![Hachiware animated Codex pet actions](assets/animations/hachiware-actions.gif)

## Features / 特点

- Three independently installable Codex desktop pets. / 三个可以独立安装的 Codex 桌宠。
- Codex v2 sprite sheets with 11 animation rows. / 使用包含 11 行动画的 Codex v2 精灵图。
- Sixteen mouse-look directions for each character. / 每个角色均包含 16 个鼠标视线方向。
- Balanced visual scale across all three characters. / 三个角色采用统一的视觉尺寸比例。
- Calm animation timing with restrained movement. / 采用较舒缓的动画节奏和克制的动作幅度。
- Transparent backgrounds with no added floor shadow or gray backing. / 使用透明背景，不添加地面阴影或灰色底图。
- Multiple redrawn expressions across different Codex states. / 在不同 Codex 状态中使用多种重绘表情。

## Repository Layout / 仓库结构

```text
chiikawa-codex-pet/
├── assets/
│   ├── previews/      # Key-frame previews / 关键帧预览
│   └── animations/    # Action GIFs / 动作动图
├── downloads/         # Single-character and complete ZIP packages / 下载包
├── patches/
│   └── agent-pet/     # Patches for using these pets with agent-pet / 用于 agent-pet 的补丁
├── chiikawa/          # Chiikawa / 吉伊
├── usagi/             # Usagi / 乌萨奇
└── hachiware/         # Hachiware / 小八
```

Each character folder contains one `pet.json` manifest and one canonical sprite sheet named `spritesheet.webp`.

每个角色文件夹只包含一个 `pet.json` 配置文件和一个名为 `spritesheet.webp` 的正式精灵图。

## Artwork Source and Disclaimer / 素材来源与声明

Artwork source: **Nagano, creator of Chiikawa**. The reference images were downloaded from the internet and redrawn by ChatGPT through keyword-guided prompts. This repository is an unofficial, fan-made adaptation intended for personal, non-commercial use. Chiikawa and its related characters and artwork belong to Nagano and the relevant rights holders. This project is not affiliated with or endorsed by them, and the character artwork should not be treated as open-source material.

素材来源：**Nagano（Chiikawa 的作者）**。参考图片下载自网络，并由 ChatGPT 根据关键词进行重绘。本仓库是非官方的爱好者适配项目，仅建议用于个人、非商业用途。Chiikawa 及相关角色与美术素材的权利归 Nagano 及相关权利方所有；本项目与其不存在从属或背书关系，请勿将角色美术素材视为开源素材使用。

## Sprite Sheet Preview / 精灵图预览

These are the actual sprite sheets included in the downloads. You can inspect every frame directly.

下面就是下载包中真正使用的精灵图，可以直接查看每一个序列帧。

### Chiikawa / 吉伊

<img src="chiikawa/spritesheet.webp" alt="Chiikawa complete Codex sprite sheet" width="768" />

### Usagi / 乌萨奇

<img src="usagi/spritesheet.webp" alt="Usagi complete Codex sprite sheet" width="768" />

### Hachiware / 小八

<img src="hachiware/spritesheet.webp" alt="Hachiware complete Codex sprite sheet" width="768" />
