# pairwise-yangge-formation-step

## 领域

游戏、图形与多媒体

## 主题

秧歌队形的子步推进与节拍时钟

## 说明

队形按子步约束推进、动画资源按就绪屏障切换、避障按连续碰撞与优先级。

初始状态下 `game/yangge.py` 中所有函数抛出 `NotImplementedError`，测试全部失败。
修复实现后运行：

```bash
python -m pytest -q
```

期望全部通过。
