"""
D{0-1}KP数据可视化模块
功能：绘制物品重量-价值散点图
"""
import matplotlib.pyplot as plt


def plot_scatter(item_sets):
    """
    绘制物品重量-价值散点图
    :param item_sets: 项集列表
    """
    # 设置中文字体，避免乱码
    plt.rcParams['font.sans-serif'] = ['SimHei']
    plt.rcParams['axes.unicode_minus'] = False

    # 提取所有物品的重量和价值
    weights = []
    values = []
    labels = []
    for i, item_set in enumerate(item_sets):
        for j, (w, v) in enumerate(item_set):
            weights.append(w)
            values.append(v)
            labels.append(f"项集{i + 1}-物品{j + 1}")

    # 绘制散点图
    plt.figure(figsize=(10, 6))
    plt.scatter(weights, values, c='blue', alpha=0.7, s=50)

    # 添加标签和标题
    plt.xlabel('重量')
    plt.ylabel('价值')
    plt.title('D{0-1}KP物品重量-价值散点图')
    plt.grid(True, linestyle='--', alpha=0.5)

    # 显示图表
    plt.show()