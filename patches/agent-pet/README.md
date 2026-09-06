# Patches for agent-pet / agent-pet 补丁

Patches against [xiangking/agent-pet](https://github.com/xiangking/agent-pet) (verified against commit `de49036`, 2026-08). Apply from the agent-pet repository root with `git apply <patch>`.

针对 [xiangking/agent-pet](https://github.com/xiangking/agent-pet) 的补丁（基于 2026 年 8 月的 `de49036` 提交验证）。在 agent-pet 仓库根目录用 `git apply <补丁文件>` 应用。

## 0001-support-v2-spritesheets.patch (required / 必需)

Upstream agent-pet only renders and validates v1 sprite sheets (8×9 grid, 1536×1872). This patch:

- `src/PetWindow.jsx`: scales the sprite sheet by width instead of a fixed height, so both v1 (9-row) and v2 (11-row) sheets render with correct 192×208 cells.
- `src-tauri/src/pet.rs`: accepts both 1536×1872 (v1) and 1536×2288 (v2) in the sprite sheet validator. Without this, v2 pets are listed as "missing or invalid sprite sheet".

上游 agent-pet 只渲染和校验 v1 精灵图（8×9 网格，1536×1872）。此补丁：

- `src/PetWindow.jsx`：改为按宽度等比缩放精灵图，v1（9 行）和 v2（11 行）都能以正确的 192×208 单元格渲染。
- `src-tauri/src/pet.rs`：尺寸校验同时接受 1536×1872（v1）和 1536×2288（v2）。不打此补丁，v2 宠物会被判定为"精灵图缺失或无效"。

The two extra v2 rows (16 mouse-look directions) are simply unused by agent-pet — all nine standard animation rows work as-is.

v2 多出的两行（16 个视线方向）在 agent-pet 中暂不使用，九行标准动画全部正常工作。

## 0002-add-cursor-monitor.patch (optional / 可选)

Adds a **Cursor IDE** live source to agent-pet, alongside the built-in Codex/Claude Code/opencode/OpenClaw/Hermes/Antigravity monitors. It polls Cursor's `composerHeaders` table in `globalStorage/state.vscdb` (read-only, via bundled rusqlite — no system sqlite3 needed, works on Windows). Agent steps map to the pet's working animation with the latest action as the speech bubble; pending approvals map to the waiting animation.

为 agent-pet 新增 **Cursor IDE** 监控源（与内置的 Codex/Claude Code/opencode/OpenClaw/Hermes/Antigravity 并列）。它以只读方式轮询 Cursor `globalStorage/state.vscdb` 中的 `composerHeaders` 表（使用内嵌的 rusqlite，不依赖系统 sqlite3，Windows 可用）。agent 干活时宠物播放工作动画、气泡显示最近动作；等待确认时播放等待动画。

## 0003-monitor-robustness.patch (recommended / 推荐)

Two robustness fixes for the live-source monitors / 监控可靠性修复两则：

- `codex_monitor.rs`: JSONL session logs (e.g. Claude Code) can contain non-UTF-8 bytes, and incremental reads can start mid-way through a multi-byte character — either one made the strict UTF-8 read fail on every poll, so the pet stopped reacting to that tool entirely. Reads are now lossy (`from_utf8_lossy`).
- `pet.rs`: when a sprite sheet is rejected during the pet scan, the reason is now logged (`RUST_LOG=info`), instead of the pet silently showing as "missing or invalid sprite sheet".

- `codex_monitor.rs`：JSONL 会话日志（如 Claude Code）可能含非 UTF-8 字节，增量读取也可能从多字节字符中间开始——两者都会让严格 UTF-8 读取每轮失败，宠物从此对该工具毫无反应。现改为容错读取（`from_utf8_lossy`）。
- `pet.rs`：扫描宠物时若精灵图被拒，现在会把具体原因写进日志（`RUST_LOG=info`），而不是只显示"精灵图缺失或无效"。

## 0004-pet-behavior.patch (recommended / 推荐)

Restores two behaviors from the Codex desktop pet that upstream agent-pet lacks / 还原上游 agent-pet 缺失的两个 Codex 桌宠行为：

- **Drag reaction**: dragging the pet window plays the sprite sheet's drag-sway rows (rows 2–3), picked by horizontal drag direction — Chiikawa cries and sways, Hachiware and Usagi wiggle per their own art. The pet settles back to idle ~0.3s after movement stops, and a drag no longer triggers the click-jump.
- **Sustained working pose**: agents only write log events at discrete steps (tool calls, replies), so the working pose previously flashed for 5 seconds and reset. It is now held for 20 seconds per event, so the pet visibly "thinks" through a whole turn.

- **拖拽反应**：拖动宠物窗口时按水平方向播放精灵图的摇摆行（第 2–3 行）——吉伊哭哭摇摆，小八和乌萨奇按各自的画开心晃动。移动停止约 0.3 秒后回到待机，拖拽结束不再误触发点击跳跃。
- **持续思考姿势**：agent 只在离散步骤（工具调用、回复）时写日志，此前工作姿势只闪现 5 秒就复位。现在每次事件保持 20 秒，宠物在整轮思考期间都会呈现思考状态。

Apply in numeric order: 0001 → 0002 → 0003 → 0004 (0002 may be skipped; the full ordered sequence is what this repo verifies). / 按编号顺序应用：0001 → 0002 → 0003 → 0004（本仓库验证的是完整顺序组合）。
