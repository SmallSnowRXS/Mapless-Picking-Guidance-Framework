# Mapless-Picking-Guidance-Framework
发表于 Sensors 的论文 Optimising Fruit Harvesting Paths: A Mapless, Occlusion-Aware Picking Framework 的代码仓库。

## 数据
百度网盘链接: https://pan.baidu.com/s/1egm-IQe_j_gc1XwjBqJiSQ?pwd=qh1t 提取码: qh1t 

BestDirectionData.zip 遮挡度和投影到相机平面的移动方向监督数据示例（100组），occ-xxxxx.txt 是编号视角下果实目标的遮挡程度，direction-xxxxx.txt 是编号视角下全局最优的下一视角方向在当前视角中的投影方向 (dx, dy)。


## 图
Figure-OccOverSteps.py 绘制某一个示例中每一步的移动方向和当前遮挡度变化。
![Figure-OccOverSteps](Figures/Figure-OccOverSteps.png)