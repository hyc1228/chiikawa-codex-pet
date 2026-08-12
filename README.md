# Chikawa Codex Parts

An unofficial, fan-made Codex desktop pet collection featuring **Chiikawa**, **Usagi**, and **Hachiware**. Download one character or install the complete three-character set.

一套非官方的 Codex 桌宠合集，包含 **吉伊（Chiikawa）**、**乌萨奇（Usagi）** 和 **小八（Hachiware）**。你可以只下载一个角色，也可以一次安装三个角色。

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
