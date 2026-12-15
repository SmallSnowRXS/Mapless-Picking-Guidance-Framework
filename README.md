# Mapless-Picking-Guidance-Framework

该仓库是本人发表于 Sensors 的论文 Optimising Fruit Harvesting Paths: A Mapless, Occlusion-Aware Picking Framework 的代码实现（因为代码比较杂乱，还在持续更新中）。文章传送门 https://doi.org/10.3390/s26123944

## 核心思路 
针对水果采摘的视角遮挡问题研究视角规划，通过 SpeedTree 导出的树模型，通过 VTK 和 Open3D 来构建仿真环境进行验证：
![alt text](Figures/Figure-Method-1.png)
利用三维环境中的光线采样来生成最佳采摘角度作为监督：
![alt text](Figures/Figure-Method-2.png)
训练了一个仅使用 RGB 输入即可预测最优移动方向和果实目标遮挡度的双任务模型，并在仿真环境中进行模拟视角规划：
![alt text](Figures/Figure-Method-3.png)

## 仿真环境的树模型示例
![alt text](Figures/Figure-Trees.png)

## 双任务模型输出示例
双任务模型输入 RGB 图像，输出当前视角下目标果实的遮挡度和下一最佳接近视角在当前视角平面的投影方向。
![alt text](Figures/Figure-NetOut.png)

## 视点规划结果示例
![alt text](Figures/Figure-Sim.png)

# 代码说明

## Figure-OccOverSteps.py 绘制每一步的移动方向和当前遮挡度变化
绘制某一个示例中每一步的移动方向和当前遮挡度变化。
![alt text](Figures/Figure-OccOverSteps.png)

## 绘制用于评估双任务模型的误差
![alt text](Figures/Figure-BoxPlot.png)

# 数据和模型
百度网盘链接: https://pan.baidu.com/s/1egm-IQe_j_gc1XwjBqJiSQ?pwd=qh1t 提取码: qh1t 
- BestDirectionData.zip 遮挡度和投影到相机平面的移动方向监督数据示例（100组），occ-xxxxx.txt 是编号视角下果实目标的遮挡程度，direction-xxxxx.txt 是编号视角下全局最优的下一视角方向在当前视角中的投影方向 (dx, dy)。

# 引用
如果你觉得我的文章或代码有帮助，希望能够引用一波，感激不尽！

@Article{s26123944,
	AUTHOR = {Ren, Xuesong and Miao, Yubin},
	TITLE = {Optimising Fruit Harvesting Paths: A Mapless, Occlusion-Aware Picking Framework},
	JOURNAL = {Sensors},
	VOLUME = {26},
	YEAR = {2026},
	NUMBER = {12},
	ARTICLE-NUMBER = {3944},
	URL = {https://www.mdpi.com/1424-8220/26/12/3944},
	PubMedID = {42356917},
	ISSN = {1424-8220},
	DOI = {10.3390/s26123944}
}
