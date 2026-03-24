"""
D{0-1}KP数据处理模块
功能：读取D{0-1}KP数据文件，解析数据格式，提供数据预处理功能
"""


def read_kp_data(file_path):
    """
    读取D{0-1}KP数据文件
    :param file_path: 数据文件路径
    :return: 项集列表、背包容量
    :raises: FileNotFoundError, ValueError
    """
    item_sets = []
    capacity = 0

    try:
        with open(file_path, 'r', encoding='utf-8') as f:
            lines = [line.strip() for line in f if line.strip()]

            # 第一行是背包容量
            capacity = int(lines[0])

            # 后续每行是一个项集的3个物品（格式：w1 v1 w2 v2 w3 v3）
            for line in lines[1:]:
                nums = list(map(int, line.split()))
                if len(nums) != 6:
                    raise ValueError(f"数据格式错误：{line}，应包含6个数字")

                # 解析为3个物品：[(w1,v1), (w2,v2), (w3,v3)]
                item1 = (nums[0], nums[1])
                item2 = (nums[2], nums[3])
                item3 = (nums[4], nums[5])
                item_sets.append([item1, item2, item3])

        return item_sets, capacity

    except FileNotFoundError:
        raise FileNotFoundError(f"数据文件不存在：{file_path}")
    except ValueError as e:
        raise ValueError(f"数据解析错误：{e}")