"""
统计概念学习程序：分散（Dispersion）与偏差（Bias）
"""

import math


def mean(data):
    return sum(data) / len(data)


def variance(data, population=True):
    m = mean(data)
    n = len(data) if population else len(data) - 1
    return sum((x - m) ** 2 for x in data) / n


def std_dev(data, population=True):
    return math.sqrt(variance(data, population))


def median(data):
    s = sorted(data)
    n = len(s)
    mid = n // 2
    return s[mid] if n % 2 != 0 else (s[mid - 1] + s[mid]) / 2


def iqr(data):
    s = sorted(data)
    n = len(s)
    q1 = median(s[:n // 2])
    q3 = median(s[(n + 1) // 2:])
    return q3 - q1, q1, q3


def data_range(data):
    return max(data) - min(data)


def bias(estimates, true_value):
    return mean(estimates) - true_value


def print_separator(title=""):
    width = 55
    if title:
        print(f"\n{'=' * width}")
        print(f"  {title}")
        print('=' * width)
    else:
        print('-' * width)


def show_dispersion(data, label="数据集"):
    print_separator(f"分散（Dispersion）— {label}")
    print(f"  数据：{data}")
    print()

    m = mean(data)
    deviations = [x - m for x in data]

    print(f"  均值（Mean）         : {m:.4f}")
    print(f"  中位数（Median）     : {median(data):.4f}")
    print()
    print(f"  极差（Range）        : {data_range(data):.4f}  ← max - min")
    q_iqr, q1, q3 = iqr(data)
    print(f"  四分位距（IQR）      : {q_iqr:.4f}  ← Q3({q3:.2f}) - Q1({q1:.2f})")
    print()
    print(f"  总体方差（Variance） : {variance(data, population=True):.4f}")
    print(f"  样本方差             : {variance(data, population=False):.4f}")
    print(f"  总体标准差（Std Dev）: {std_dev(data, population=True):.4f}")
    print(f"  样本标准差           : {std_dev(data, population=False):.4f}")
    print()

    # 显示每个数据点的偏差
    print("  各数据点与均值的偏差：")
    print(f"  {'数据':>8} {'偏差(x-μ)':>12} {'偏差²':>12}")
    print(f"  {'-'*35}")
    for x, d in zip(data, deviations):
        print(f"  {x:>8.2f} {d:>+12.4f} {d**2:>12.4f}")
    print(f"  {'-'*35}")
    print(f"  {'合计':>8} {sum(deviations):>+12.4f} {sum(d**2 for d in deviations):>12.4f}")
    print(f"\n  ⚡ 偏差之和 ≈ 0（均值的性质）")


def show_bias(true_value, biased_estimates, unbiased_estimates):
    print_separator("偏差（Bias）")
    print(f"  真实值（True Value）: {true_value}")
    print()

    # 有偏估计
    b_bias = bias(biased_estimates, true_value)
    b_mean = mean(biased_estimates)
    print(f"  [有偏估计] 样本: {biased_estimates}")
    print(f"    估计均值    : {b_mean:.4f}")
    print(f"    偏差        : {b_mean:.4f} - {true_value} = {b_bias:+.4f}  ← 系统性偏差！")
    print()

    # 无偏估计
    u_bias = bias(unbiased_estimates, true_value)
    u_mean = mean(unbiased_estimates)
    print(f"  [无偏估计] 样本: {unbiased_estimates}")
    print(f"    估计均值    : {u_mean:.4f}")
    print(f"    偏差        : {u_mean:.4f} - {true_value} = {u_bias:+.4f}  ← 接近 0")
    print()
    print("  结论：偏差 = E[估计量] - 真实值")
    print("        偏差为 0 → 无偏估计（Unbiased Estimator）")


def show_comparison():
    print_separator("分散 vs 偏差：直觉对比")
    examples = [
        ("低分散，低偏差", [9.8, 10.0, 10.1, 9.9, 10.0], 10.0),
        ("高分散，低偏差", [5.0, 15.0, 8.0, 12.0, 10.0], 10.0),
        ("低分散，高偏差", [7.8, 8.0, 8.1, 7.9, 8.0],   10.0),
        ("高分散，高偏差", [3.0, 13.0, 6.0, 10.0, 8.0],  10.0),
    ]

    print(f"\n  真实值 = 10.0\n")
    print(f"  {'类型':<18} {'均值':>6} {'偏差':>8} {'标准差':>8}")
    print(f"  {'-'*44}")
    for label, data, true_val in examples:
        m = mean(data)
        b = m - true_val
        s = std_dev(data)
        print(f"  {label:<18} {m:>6.2f} {b:>+8.2f} {s:>8.4f}")

    print()
    print("  分散（Dispersion）= 数据的离散程度（标准差衡量）")
    print("  偏差（Bias）      = 估计值偏离真实值的程度")


def main():
    print("\n" + "=" * 55)
    print("   统计概念：分散（Dispersion）与偏差（Bias）")
    print("=" * 55)

    # 示例 1：低分散数据
    data_low = [9, 10, 11, 10, 10]
    show_dispersion(data_low, "低分散数据")

    # 示例 2：高分散数据
    data_high = [2, 5, 10, 15, 18]
    show_dispersion(data_high, "高分散数据")

    # 偏差演示
    true_val = 50
    biased = [45, 44, 46, 45, 43]       # 系统性偏低
    unbiased = [48, 52, 49, 51, 50]     # 围绕真实值波动
    show_bias(true_val, biased, unbiased)

    # 综合对比
    show_comparison()

    print_separator()
    print("  关键公式总结：")
    print("  均值   μ = Σx / n")
    print("  方差   σ² = Σ(x-μ)² / n")
    print("  标准差 σ = √σ²")
    print("  偏差   Bias = E[θ̂] - θ")
    print("=" * 55 + "\n")


if __name__ == "__main__":
    main()
