"""
D{0-1}背包问题动态规划求解模块
功能：实现动态规划算法求解D{0-1}KP问题，计算最优解
"""
import time


def dynamic_programming_solve(item_sets, capacity):
    """
    动态规划求解D{0-1}KP问题
    :param item_sets: 项集列表，每个项集包含3个物品，格式：[[w1,v1], [w2,v2], [w3,v3], ...]
    :param capacity: 背包容量
    :return: 最优价值、选中物品列表、求解时间
    """
    start_time = time.time()

    # 初始化DP表：dp[i][j]表示前i个项集，容量j时的最大价值
    n = len(item_sets)
    dp = [[0] * (capacity + 1) for _ in range(n + 1)]

    # 填充DP表
    for i in range(1, n + 1):
        item_set = item_sets[i - 1]  # 当前项集的3个物品
        for j in range(1, capacity + 1):
            # 不选当前项集的任何物品
            dp[i][j] = dp[i - 1][j]

            # 遍历当前项集的3个物品，选择最优的一个
            for (weight, value) in item_set:
                if weight <= j and dp[i - 1][j - weight] + value > dp[i][j]:
                    dp[i][j] = dp[i - 1][j - weight] + value

    # 回溯找到选中的物品
    selected_items = []
    remaining_capacity = capacity
    for i in range(n, 0, -1):
        if dp[i][remaining_capacity] != dp[i - 1][remaining_capacity]:
            item_set = item_sets[i - 1]
            # 找到当前项集中被选中的物品
            for idx, (weight, value) in enumerate(item_set):
                if weight <= remaining_capacity and dp[i - 1][remaining_capacity - weight] + value == dp[i][
                    remaining_capacity]:
                    selected_items.append({
                        "item_set_index": i - 1,
                        "item_index": idx,
                        "weight": weight,
                        "value": value
                    })
                    remaining_capacity -= weight
                    break

    # 计算求解时间
    solve_time = time.time() - start_time

    return dp[n][capacity], selected_items[::-1], solve_time


def sort_item_sets_by_ratio(item_sets):
    """
    按项集第三项的价值重量比非递增排序
    :param item_sets: 项集列表
    :return: 排序后的项集列表
    """

    # 计算每个项集第三项的价值重量比
    def get_ratio(item_set):
        weight = item_set[2][0]
        value = item_set[2][1]
        return value / weight if weight != 0 else 0

    # 按比值降序排序
    sorted_item_sets = sorted(item_sets, key=get_ratio, reverse=True)
    return sorted_item_sets