# Chiikawa Family Codex Pets

An unofficial, fan-made desktop pet pack for Codex, featuring **Chiikawa**, **Usagi**, and **Hachiware**. Each character uses the Codex v2 sprite format with calm animation timing, multiple original expressions, and 16 mouse-look directions.

一套非官方的 Codex 桌宠包，包含 **吉伊（Chiikawa）**、**乌萨奇（Usagi）** 和 **小八（Hachiware）**。三个角色均使用 Codex v2 精灵图格式，保留多种原始表情，并采用较舒缓的动画节奏和 16 个鼠标视线方向。

<p align="center">
  <a href="https://github.com/hyc1228/chiikawa-codex-pet/archive/refs/heads/main.zip"><strong>Download all pets / 下载全部桌宠</strong></a>
</p>

## Preview / 角色预览

### Chiikawa / 吉伊

![Chiikawa Codex desktop pet preview](assets/previews/chiikawa.png)

### Usagi / 乌萨奇

![Usagi Codex desktop pet preview](assets/previews/usagi.png)

### Hachiware / 小八

![Hachiware Codex desktop pet preview](assets/previews/hachiware.png)

## Animation Showcase / 动作展示

Each card loops through the pet's real Codex sprite frames: idle, dragging, happy, jumping, reaction, thinking, working, reviewing, and mouse-look directions. The README playback is intentionally relaxed so every expression is easy to see.

每张卡片都直接播放桌宠在 Codex 中使用的正式精灵帧，依次展示待机、拖拽、开心、跳跃、情绪反馈、思考等待、工作、检查和视线跟随。README 中的播放节奏经过适当放慢，方便看清每个表情和动作。

### Chiikawa / 吉伊

![Chiikawa animated Codex pet actions](assets/animations/chiikawa-actions.gif)

### Usagi / 乌萨奇

![Usagi animated Codex pet actions](assets/animations/usagi-actions.gif)

### Hachiware / 小八

![Hachiware animated Codex pet actions](assets/animations/hachiware-actions.gif)

## Features / 特点

- Three separately selectable Codex desktop pets. / 三个可以分别选择的 Codex 桌宠。
- Codex v2 sprite sheets with 11 animation rows. / 使用包含 11 行动画的 Codex v2 精灵图。
- Sixteen subtle mouse-look directions for each character. / 每个角色均包含 16 个轻微的鼠标视线方向。
- Short idle blinks and restrained movement to avoid rapid frame switching. / 缩短闲置眨眼过程，并控制动作幅度，避免快速切帧。
- Transparent backgrounds with no added floor shadow or gray backing. / 使用透明背景，不添加地面阴影或灰色底图。
- Multiple redrawn expressions are used across different Codex states. / 在不同 Codex 状态中使用多种重绘表情。

## Installation

1. Download this repository as a ZIP file, or clone it with Git.
2. Quit Codex completely.
3. Copy the character folders you want into the matching locations:

   - `chiikawa` → `~/.codex/pets/chiikawa`
   - `usagi` → `~/.codex/pets/usagi`
   - `hachiware` → `~/.codex/pets/hachiware`

4. Reopen Codex and select the character in the desktop pet settings.

If a folder with the same name already exists, rename it as a backup before copying the new version.

## 安装方法

1. 下载本仓库的 ZIP 文件，或使用 Git 克隆仓库。
2. 完全退出 Codex。
3. 将需要的角色文件夹复制到对应位置：

   - `chiikawa` → `~/.codex/pets/chiikawa`
   - `usagi` → `~/.codex/pets/usagi`
   - `hachiware` → `~/.codex/pets/hachiware`

4. 重新打开 Codex，在桌宠设置中选择对应角色。

如果目标位置已经存在同名文件夹，建议先将旧文件夹改名备份，再复制新版本。

## Repository Layout / 仓库结构

```text
chiikawa-codex-pet/
├── assets/
│   ├── previews/      # Character preview images / 角色预览图
│   └── animations/    # README action GIFs / README 动作动图
├── chiikawa/          # Chiikawa / 吉伊
├── usagi/             # Usagi / 乌萨奇
└── hachiware/         # Hachiware / 小八
```

Each character folder contains a `pet.json` manifest, a versioned Codex v2 sprite sheet, and a compatibility copy named `spritesheet.webp`.

每个角色文件夹均包含 `pet.json` 配置文件、带版本号的 Codex v2 精灵图，以及名为 `spritesheet.webp` 的兼容副本。

## Artwork Source and Disclaimer / 素材来源与声明

Artwork source: **Nagano, creator of Chiikawa**. The reference images were downloaded from the internet and redrawn by ChatGPT through keyword-guided prompts. This repository is an unofficial, fan-made adaptation intended for personal, non-commercial use. Chiikawa and its related characters and artwork belong to Nagano and the relevant rights holders. This project is not affiliated with or endorsed by them, and the character artwork should not be treated as open-source material.

素材来源：**Nagano（Chiikawa 的作者）**。参考图片下载自网络，并由 ChatGPT 根据关键词进行重绘。本仓库是非官方的爱好者适配项目，仅建议用于个人、非商业用途。Chiikawa 及相关角色与美术素材的权利归 Nagano 及相关权利方所有；本项目与其不存在从属或背书关系，请勿将角色美术素材视为开源素材使用。

<details>
<summary>Sprite sheet checksums / 精灵图校验值</summary>

### Chiikawa / 吉伊

```text
27fbc29b2d75084003fde2063d26763c5b4a7d400573fa1c90a6fa8fc4a41465
```

### Usagi / 乌萨奇

```text
9d952e0304ce0d38827cf05ecb8c528da95c6ddd7cd71c5f0321bdecc11fb5f7
```

### Hachiware / 小八

```text
2c9ce1a90e8efc459f85f6b0aaea23d4824abeb5e0fe3118092a50113126f518
```

</details>
