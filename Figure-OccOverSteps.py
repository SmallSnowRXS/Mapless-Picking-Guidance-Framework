import matplotlib.pyplot as plt

# 导出每一步的数据
data_text = '''
0, 0.37574133, -0.63432699, 0.00000000, 0.50051493
1, 0.40858123, -0.48349670, 0.10792208, 0.47903391
3, 0.55025345, -0.77457768, 0.00000000, 0.45987429
4, 0.51191497, -0.60177684, 0.00000000, 0.45425547
5, 0.49046293, -0.84598726, 0.00000000, 0.45226421
6, 0.56299073, -0.72824711, 0.00000000, 0.43161290
7, 0.38590443, -0.81523216, 0.00000000, 0.41710695
8, 0.41293538, -0.76420087, 0.00000000, 0.38415460
9, 0.37096551, -0.56411695, 0.06491753, 0.35191787
10, 0.24081887, -0.68112373, 0.07805739, 0.32889435
11, 0.24372999, -0.68123317, 0.07503684, 0.29263553
12, 0.22334728, -0.52902931, 0.24762341, 0.26242874
13, 0.26219574, -0.68517137, 0.05263290, 0.24223726
14, -0.04890607, -0.60629457, 0.34479936, 0.20879121
15, 0.11674677, -0.50474316, 0.37851007, 0.15816981
16, 0.26882046, -0.55143398, 0.17974555, 0.12515433
17, 0.16930357, -0.39579508, 0.43490136, 0.08662417
18, -0.01400299, -0.36974353, 0.61625348, 0.01657264
'''

steps = []
x_vals = []
y_vals = []
z_vals = []
occlusions = []

for line in data_text.strip().split('\n'):
    parts = line.split(',')
    step = int(parts[0].strip())
    x = abs(float(parts[1].strip()))
    y = abs(float(parts[2].strip()))
    z = float(parts[3].strip())
    occlusion = float(parts[4].strip())
    steps.append(step)
    x_vals.append(x)
    y_vals.append(y)
    z_vals.append(z)
    occlusions.append(occlusion)

# 绘图
plt.figure(figsize=(10,6))
plt.plot(steps, x_vals, label='$d_x$')
plt.plot(steps, y_vals, label='$d_y$')
plt.plot(steps, z_vals, label='$d_z$')
plt.plot(steps, occlusions, label='$occ$')
plt.xticks(range(19))
plt.xlabel('Step')
plt.ylabel('Absolute Value')
plt.title('Camera Movement and Target Occlusion over Steps')
plt.legend()
plt.grid(True)
plt.show()
