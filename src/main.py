"""
D{0-1}背包问题求解系统 - 主程序
功能：提供图形用户界面，整合所有模块功能
"""
import tkinter as tk
from tkinter import filedialog, messagebox, ttk
import os
from data_processor import read_kp_data
from knapsack_algorithm import dynamic_programming_solve, sort_item_sets_by_ratio
from visualization import plot_scatter
from file_io import save_result_to_txt, save_result_to_excel


class KP_GUI:
    def __init__(self, root):
        self.root = root
        self.root.title("D{0-1}背包问题求解系统")
        self.root.geometry("800x600")

        # 全局变量
        self.item_sets = []
        self.capacity = 0
        self.result_data = {}

        # 创建界面组件
        self._create_widgets()

    def _create_widgets(self):
        """创建GUI组件"""
        # 菜单栏
        menubar = tk.Menu(self.root)
        self.root.config(menu=menubar)

        # 文件菜单
        file_menu = tk.Menu(menubar, tearoff=0)
        menubar.add_cascade(label="文件", menu=file_menu)
        file_menu.add_command(label="打开数据文件", command=self.open_data_file)
        file_menu.add_separator()
        file_menu.add_command(label="保存结果为TXT", command=self.save_result_txt)
        file_menu.add_command(label="保存结果为Excel", command=self.save_result_excel)
        file_menu.add_separator()
        file_menu.add_command(label="退出", command=self.root.quit)

        # 功能按钮区
        btn_frame = ttk.Frame(self.root, padding="10")
        btn_frame.pack(fill=tk.X)

        ttk.Button(btn_frame, text="绘制散点图", command=self.plot_scatter).pack(side=tk.LEFT, padx=5)
        ttk.Button(btn_frame, text="按价值重量比排序", command=self.sort_item_sets).pack(side=tk.LEFT, padx=5)
        ttk.Button(btn_frame, text="求解最优解", command=self.solve_knapsack).pack(side=tk.LEFT, padx=5)

        # 数据显示区
        data_frame = ttk.LabelFrame(self.root, text="数据预览", padding="10")
        data_frame.pack(fill=tk.BOTH, expand=True, padx=10, pady=5)

        # 滚动条
        scroll_x = ttk.Scrollbar(data_frame, orient=tk.HORIZONTAL)
        scroll_y = ttk.Scrollbar(data_frame, orient=tk.VERTICAL)

        # 数据表格
        self.data_tree = ttk.Treeview(data_frame,
                                      columns=("项集", "物品1(重量,价值)", "物品2(重量,价值)", "物品3(重量,价值)"),
                                      xscrollcommand=scroll_x.set,
                                      yscrollcommand=scroll_y.set)
        self.data_tree.heading("#0", text="索引")
        self.data_tree.heading("项集", text="项集")
        self.data_tree.heading("物品1(重量,价值)", text="物品1")
        self.data_tree.heading("物品2(重量,价值)", text="物品2")
        self.data_tree.heading("物品3(重量,价值)", text="物品3")

        scroll_x.config(command=self.data_tree.xview)
        scroll_y.config(command=self.data_tree.yview)

        scroll_x.pack(side=tk.BOTTOM, fill=tk.X)
        scroll_y.pack(side=tk.RIGHT, fill=tk.Y)
        self.data_tree.pack(fill=tk.BOTH, expand=True)

        # 结果显示区
        result_frame = ttk.LabelFrame(self.root, text="求解结果", padding="10")
        result_frame.pack(fill=tk.X, padx=10, pady=5)

        self.result_text = tk.Text(result_frame, height=8)
        self.result_text.pack(fill=tk.X)

    def open_data_file(self):
        """打开数据文件"""
        file_path = filedialog.askopenfilename(
            title="选择D{0-1}KP数据文件",
            filetypes=[("文本文件", "*.txt"), ("所有文件", "*.*")]
        )
        if not file_path:
            return

        try:
            self.item_sets, self.capacity = read_kp_data(file_path)
            self._update_data_table()
            messagebox.showinfo("成功", f"读取数据成功！\n项集数量：{len(self.item_sets)}\n背包容量：{self.capacity}")
        except Exception as e:
            messagebox.showerror("错误", f"读取数据失败：{str(e)}")

    def _update_data_table(self):
        """更新数据表格"""
        # 清空表格
        for item in self.data_tree.get_children():
            self.data_tree.delete(item)

        # 填充数据
        for i, item_set in enumerate(self.item_sets):
            item1 = f"{item_set[0][0]},{item_set[0][1]}"
            item2 = f"{item_set[1][0]},{item_set[1][1]}"
            item3 = f"{item_set[2][0]},{item_set[2][1]}"
            self.data_tree.insert("", tk.END, text=str(i + 1), values=(f"项集{i + 1}", item1, item2, item3))

    def plot_scatter(self):
        """绘制散点图"""
        if not self.item_sets:
            messagebox.showwarning("警告", "请先读取数据文件！")
            return
        plot_scatter(self.item_sets)

    def sort_item_sets(self):
        """按第三项价值重量比排序"""
        if not self.item_sets:
            messagebox.showwarning("警告", "请先读取数据文件！")
            return

        self.item_sets = sort_item_sets_by_ratio(self.item_sets)
        self._update_data_table()
        messagebox.showinfo("成功", "已按项集第三项的价值重量比非递增排序！")

    def solve_knapsack(self):
        """求解最优解"""
        if not self.item_sets:
            messagebox.showwarning("警告", "请先读取数据文件！")
            return

        try:
            max_value, selected_items, solve_time = dynamic_programming_solve(self.item_sets, self.capacity)

            # 保存结果
            self.result_data = {
                "capacity": self.capacity,
                "max_value": max_value,
                "selected_items": selected_items,
                "solve_time": solve_time
            }

            # 显示结果
            result_str = f"背包容量：{self.capacity}\n"
            result_str += f"最优价值：{max_value}\n"
            result_str += f"求解时间：{solve_time:.6f}秒\n"
            result_str += "\n选中物品列表：\n"
            result_str += "项集索引\t物品索引\t重量\t价值\n"
            for item in selected_items:
                result_str += f"{item['item_set_index'] + 1}\t\t{item['item_index'] + 1}\t\t{item['weight']}\t{item['value']}\n"

            self.result_text.delete(1.0, tk.END)
            self.result_text.insert(tk.END, result_str)

        except Exception as e:
            messagebox.showerror("错误", f"求解失败：{str(e)}")

    def save_result_txt(self):
        """保存结果为TXT"""
        if not self.result_data:
            messagebox.showwarning("警告", "请先求解最优解！")
            return

        file_path = filedialog.asksaveasfilename(
            title="保存结果为TXT",
            defaultextension=".txt",
            filetypes=[("文本文件", "*.txt"), ("所有文件", "*.*")]
        )
        if file_path:
            save_result_to_txt(self.result_data, file_path)
            messagebox.showinfo("成功", f"结果已保存到：{file_path}")

    def save_result_excel(self):
        """保存结果为Excel"""
        if not self.result_data:
            messagebox.showwarning("警告", "请先求解最优解！")
            return

        file_path = filedialog.asksaveasfilename(
            title="保存结果为Excel",
            defaultextension=".xlsx",
            filetypes=[("Excel文件", "*.xlsx"), ("所有文件", "*.*")]
        )
        if file_path:
            save_result_to_excel(self.result_data, file_path)
            messagebox.showinfo("成功", f"结果已保存到：{file_path}")


if __name__ == "__main__":
    # 安装依赖提示
    try:
        import pandas as pd
        import matplotlib.pyplot as plt
    except ImportError:
        print("请先安装依赖：pip install pandas matplotlib openpyxl")
        exit(1)

    root = tk.Tk()
    app = KP_GUI(root)
    root.mainloop()