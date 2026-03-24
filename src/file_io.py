"""
D{0-1}KP结果导出模块
功能：将最优解结果保存为TXT或Excel文件
"""
import os
import pandas as pd


def save_result_to_txt(result_data, file_path):
    """
    保存结果到TXT文件
    :param result_data: 结果字典（包含最优价值、选中物品、求解时间等）
    :param file_path: 保存路径
    """
    # 确保目录存在
    os.makedirs(os.path.dirname(file_path), exist_ok=True)

    with open(file_path, 'w', encoding='utf-8') as f:
        f.write("D{0-1}背包问题求解结果\n")
        f.write("=" * 50 + "\n")
        f.write(f"背包容量：{result_data['capacity']}\n")
        f.write(f"最优价值：{result_data['max_value']}\n")
        f.write(f"求解时间：{result_data['solve_time']:.6f}秒\n")
        f.write("\n选中物品列表：\n")
        f.write("项集索引\t物品索引\t重量\t价值\n")
        for item in result_data['selected_items']:
            f.write(f"{item['item_set_index'] + 1}\t\t{item['item_index'] + 1}\t\t{item['weight']}\t{item['value']}\n")


def save_result_to_excel(result_data, file_path):
    """
    保存结果到Excel文件
    :param result_data: 结果字典
    :param file_path: 保存路径
    """
    os.makedirs(os.path.dirname(file_path), exist_ok=True)

    # 创建Excel写入器
    with pd.ExcelWriter(file_path, engine='openpyxl') as writer:
        # 基本信息
        basic_info = pd.DataFrame({
            '背包容量': [result_data['capacity']],
            '最优价值': [result_data['max_value']],
            '求解时间(秒)': [result_data['solve_time']]
        })
        basic_info.to_excel(writer, sheet_name='基本信息', index=False)

        # 选中物品
        if result_data['selected_items']:
            selected_df = pd.DataFrame(result_data['selected_items'])
            selected_df.columns = ['项集索引', '物品索引', '重量', '价值']
            selected_df.to_excel(writer, sheet_name='选中物品', index=False)