#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
快餐订单数据分析与可视化
功能：
1. 生成模拟快餐订单数据
2. 数据清洗与预处理
3. 多维度数据分析
4. 丰富的可视化图表
"""

import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns
from datetime import datetime, timedelta
import random
import warnings
warnings.filterwarnings('ignore')

# 设置中文字体
plt.rcParams['font.sans-serif'] = ['SimHei', 'DejaVu Sans']
plt.rcParams['axes.unicode_minus'] = False

# 设置绘图风格
sns.set_style("whitegrid")
sns.set_palette("husl")


def generate_mock_data(num_orders=1000):
    """
    生成模拟快餐订单数据
    
    参数:
        num_orders: 订单数量
    
    返回:
        DataFrame: 包含订单信息的DataFrame
    """
    print(f"正在生成 {num_orders} 条模拟订单数据...")
    
    # 定义菜单项
    menu_items = {
        '汉堡': [15.9, 18.9, 22.9, 25.9],
        '薯条': [8.9, 10.9, 12.9],
        '可乐': [5.9, 7.9, 9.9],
        '炸鸡': [12.9, 16.9, 19.9, 23.9],
        '沙拉': [11.9, 14.9, 17.9],
        '冰淇淋': [6.9, 8.9, 10.9],
        '咖啡': [9.9, 12.9, 15.9],
        '三明治': [13.9, 16.9, 19.9]
    }
    
    # 定义时间段
    time_periods = ['早餐', '午餐', '下午茶', '晚餐', '夜宵']
    time_weights = [0.15, 0.35, 0.15, 0.25, 0.10]
    
    # 定义支付方式
    payment_methods = ['微信支付', '支付宝', '现金', '银行卡', '会员积分']
    payment_weights = [0.35, 0.30, 0.15, 0.10, 0.10]
    
    # 定义门店
    stores = ['北京朝阳店', '上海浦东店', '广州天河店', '深圳南山店', '杭州西湖店']
    
    # 定义顾客类型
    customer_types = ['散客', '会员', '企业客户', '外卖平台']
    customer_weights = [0.30, 0.40, 0.10, 0.20]
    
    orders = []
    base_date = datetime(2024, 1, 1)
    
    for i in range(num_orders):
        order_id = f"ORD{base_date.year}{str(i+1).zfill(6)}"
        
        # 随机生成订单日期（一年内）
        days_offset = random.randint(0, 364)
        order_date = base_date + timedelta(days=days_offset)
        
        # 随机生成订单时间
        hour = random.choices(
            range(24),
            weights=[1,1,1,1,1,2,4,6,8,10,12,14,12,10,8,10,12,14,12,10,8,6,4,2],
            k=1
        )[0]
        minute = random.randint(0, 59)
        order_time = order_date.replace(hour=hour, minute=minute)
        
        # 确定时间段
        if 6 <= hour < 9:
            period = '早餐'
        elif 11 <= hour < 14:
            period = '午餐'
        elif 14 <= hour < 17:
            period = '下午茶'
        elif 17 <= hour < 21:
            period = '晚餐'
        else:
            period = '夜宵'
        
        # 随机选择商品
        item_category = random.choice(list(menu_items.keys()))
        item_price = random.choice(menu_items[item_category])
        quantity = random.choices([1, 2, 3, 4, 5], weights=[0.5, 0.25, 0.15, 0.07, 0.03], k=1)[0]
        
        # 计算金额
        amount = item_price * quantity
        
        # 其他信息
        store = random.choice(stores)
        payment_method = random.choices(payment_methods, weights=payment_weights, k=1)[0]
        customer_type = random.choices(customer_types, weights=customer_weights, k=1)[0]
        is_member = customer_type == '会员' or (random.random() < 0.3 and customer_type == '散客')
        discount = random.uniform(0.85, 1.0) if is_member else 1.0
        final_amount = round(amount * discount, 2)
        
        # 满意度评分 (1-5)
        satisfaction = random.choices([1, 2, 3, 4, 5], weights=[0.02, 0.05, 0.15, 0.38, 0.40], k=1)[0]
        
        order = {
            '订单ID': order_id,
            '订单日期': order_date.strftime('%Y-%m-%d'),
            '订单时间': order_time.strftime('%H:%M:%S'),
            '小时': hour,
            '时间段': period,
            '门店': store,
            '商品类别': item_category,
            '单价': item_price,
            '数量': quantity,
            '原价金额': round(amount, 2),
            '支付方式': payment_method,
            '顾客类型': customer_type,
            '是否会员': is_member,
            '折扣率': round(discount, 2),
            '实际金额': final_amount,
            '满意度': satisfaction
        }
        
        orders.append(order)
    
    df = pd.DataFrame(orders)
    print(f"✓ 数据生成完成，共 {len(df)} 条记录")
    return df


def data_cleaning(df):
    """
    数据清洗与预处理
    
    参数:
        df: 原始数据DataFrame
    
    返回:
        DataFrame: 清洗后的数据
    """
    print("\n开始数据清洗...")
    
    # 检查缺失值
    missing_values = df.isnull().sum()
    if missing_values.sum() > 0:
        print(f"发现缺失值:\n{missing_values[missing_values > 0]}")
        df = df.dropna()
    
    # 检查重复值
    duplicates = df.duplicated().sum()
    if duplicates > 0:
        print(f"发现 {duplicates} 条重复记录，已删除")
        df = df.drop_duplicates()
    
    # 数据类型转换
    df['订单日期'] = pd.to_datetime(df['订单日期'])
    df['订单时间'] = pd.to_datetime(df['订单时间'], format='%H:%M:%S').dt.time
    
    # 添加新特征
    df['月份'] = df['订单日期'].dt.month
    df['星期'] = df['订单日期'].dt.day_name()
    df['是否周末'] = df['星期'].isin(['Saturday', 'Sunday'])
    
    # 异常值检测（基于实际金额）
    Q1 = df['实际金额'].quantile(0.25)
    Q3 = df['实际金额'].quantile(0.75)
    IQR = Q3 - Q1
    lower_bound = Q1 - 3 * IQR
    upper_bound = Q3 + 3 * IQR
    
    outliers = df[(df['实际金额'] < lower_bound) | (df['实际金额'] > upper_bound)]
    if len(outliers) > 0:
        print(f"发现 {len(outliers)} 个异常值，已删除")
        df = df[(df['实际金额'] >= lower_bound) & (df['实际金额'] <= upper_bound)]
    
    print(f"✓ 数据清洗完成，剩余 {len(df)} 条有效记录")
    return df


def analyze_sales_overview(df):
    """
    销售概览分析
    
    参数:
        df: 清洗后的数据DataFrame
    
    返回:
        dict: 包含各项指标的字典
    """
    print("\n=== 销售概览分析 ===")
    
    total_orders = len(df)
    total_revenue = df['实际金额'].sum()
    avg_order_value = df['实际金额'].mean()
    total_items = df['数量'].sum()
    avg_satisfaction = df['满意度'].mean()
    
    overview = {
        '总订单数': total_orders,
        '总销售额': round(total_revenue, 2),
        '平均客单价': round(avg_order_value, 2),
        '总商品数量': total_items,
        '平均满意度': round(avg_satisfaction, 2)
    }
    
    print(f"总订单数: {total_orders}")
    print(f"总销售额: ¥{total_revenue:,.2f}")
    print(f"平均客单价: ¥{avg_order_value:.2f}")
    print(f"总商品数量: {total_items}")
    print(f"平均满意度: {avg_satisfaction:.2f}/5.0")
    
    return overview


def analyze_by_time(df):
    """
    时间维度分析
    
    参数:
        df: 清洗后的数据DataFrame
    
    返回:
        tuple: (按小时统计，按时间段统计，按月份统计，按星期统计)
    """
    print("\n=== 时间维度分析 ===")
    
    # 按小时统计
    hourly_stats = df.groupby('小时').agg({
        '订单ID': 'count',
        '实际金额': ['sum', 'mean']
    }).round(2)
    hourly_stats.columns = ['订单数', '销售额', '客单价']
    
    # 按时间段统计
    period_stats = df.groupby('时间段').agg({
        '订单ID': 'count',
        '实际金额': ['sum', 'mean']
    }).round(2)
    period_stats.columns = ['订单数', '销售额', '客单价']
    
    # 按月份统计
    monthly_stats = df.groupby('月份').agg({
        '订单ID': 'count',
        '实际金额': ['sum', 'mean']
    }).round(2)
    monthly_stats.columns = ['订单数', '销售额', '客单价']
    
    # 按星期统计
    weekly_stats = df.groupby('星期').agg({
        '订单ID': 'count',
        '实际金额': ['sum', 'mean']
    }).round(2)
    weekly_stats.columns = ['订单数', '销售额', '客单价']
    
    print("✓ 时间维度分析完成")
    return hourly_stats, period_stats, monthly_stats, weekly_stats


def analyze_by_category(df):
    """
    商品类别分析
    
    参数:
        df: 清洗后的数据DataFrame
    
    返回:
        DataFrame: 商品类别统计
    """
    print("\n=== 商品类别分析 ===")
    
    category_stats = df.groupby('商品类别').agg({
        '订单ID': 'count',
        '数量': 'sum',
        '实际金额': ['sum', 'mean']
    }).round(2)
    category_stats.columns = ['订单数', '销售数量', '销售额', '平均单价']
    category_stats = category_stats.sort_values('销售额', ascending=False)
    
    print(category_stats)
    print("✓ 商品类别分析完成")
    return category_stats


def analyze_by_store(df):
    """
    门店分析
    
    参数:
        df: 清洗后的数据DataFrame
    
    返回:
        DataFrame: 门店统计
    """
    print("\n=== 门店分析 ===")
    
    store_stats = df.groupby('门店').agg({
        '订单ID': 'count',
        '数量': 'sum',
        '实际金额': ['sum', 'mean'],
        '满意度': 'mean'
    }).round(2)
    store_stats.columns = ['订单数', '销售数量', '销售额', '客单价', '平均满意度']
    store_stats = store_stats.sort_values('销售额', ascending=False)
    
    print(store_stats)
    print("✓ 门店分析完成")
    return store_stats


def analyze_by_payment(df):
    """
    支付方式分析
    
    参数:
        df: 清洗后的数据DataFrame
    
    返回:
        DataFrame: 支付方式统计
    """
    print("\n=== 支付方式分析 ===")
    
    payment_stats = df.groupby('支付方式').agg({
        '订单ID': 'count',
        '实际金额': ['sum', 'mean']
    }).round(2)
    payment_stats.columns = ['订单数', '销售额', '客单价']
    payment_stats = payment_stats.sort_values('销售额', ascending=False)
    
    print(payment_stats)
    print("✓ 支付方式分析完成")
    return payment_stats


def analyze_customer_behavior(df):
    """
    顾客行为分析
    
    参数:
        df: 清洗后的数据DataFrame
    
    返回:
        tuple: (顾客类型统计，会员分析)
    """
    print("\n=== 顾客行为分析 ===")
    
    # 顾客类型统计
    customer_stats = df.groupby('顾客类型').agg({
        '订单ID': 'count',
        '实际金额': ['sum', 'mean'],
        '满意度': 'mean'
    }).round(2)
    customer_stats.columns = ['订单数', '销售额', '客单价', '平均满意度']
    customer_stats = customer_stats.sort_values('销售额', ascending=False)
    
    # 会员分析
    member_stats = df.groupby('是否会员').agg({
        '订单ID': 'count',
        '实际金额': ['sum', 'mean'],
        '满意度': 'mean'
    }).round(2)
    member_stats.columns = ['订单数', '销售额', '客单价', '平均满意度']
    
    print("顾客类型统计:")
    print(customer_stats)
    print("\n会员与非会员对比:")
    print(member_stats)
    print("✓ 顾客行为分析完成")
    
    return customer_stats, member_stats


def create_visualizations(df, overview, hourly_stats, period_stats, monthly_stats, 
                         weekly_stats, category_stats, store_stats, payment_stats,
                         customer_stats, member_stats):
    """
    创建可视化图表
    
    参数:
        df: 清洗后的数据
        各种统计分析结果
    """
    print("\n=== 生成可视化图表 ===")
    
    # 创建图形
    fig = plt.figure(figsize=(20, 24))
    
    # 1. 销售概览指标卡
    ax1 = fig.add_subplot(5, 3, 1)
    ax1.axis('off')
    metrics = [
        f"总订单数\n{overview['总订单数']:,}",
        f"总销售额\n¥{overview['总销售额']:,.2f}",
        f"平均客单价\n¥{overview['平均客单价']:.2f}",
        f"平均满意度\n{overview['平均满意度']}/5.0",
        f"总商品数\n{overview['总商品数量']:,}"
    ]
    colors = ['#2ecc71', '#e74c3c', '#3498db', '#f39c12', '#9b59b6']
    for i, metric in enumerate(metrics):
        ax1.text(0.2 + i*0.16, 0.5, metric, ha='center', va='center', 
                fontsize=11, fontweight='bold',
                bbox=dict(boxstyle='round', facecolor=colors[i], alpha=0.8))
    ax1.set_title('销售概览', fontsize=16, fontweight='bold', pad=20)
    ax1.set_xlim(0, 1)
    ax1.set_ylim(0, 1)
    
    # 2. 小时销售趋势
    ax2 = fig.add_subplot(5, 3, 2)
    hours = hourly_stats.index
    ax2.bar(hours, hourly_stats['销售额'], color='#3498db', alpha=0.7, label='销售额')
    ax2_twin = ax2.twinx()
    ax2_twin.plot(hours, hourly_stats['订单数'], color='#e74c3c', marker='o', 
                  linewidth=2, markersize=6, label='订单数')
    ax2.set_xlabel('小时', fontsize=12)
    ax2.set_ylabel('销售额 (元)', fontsize=12, color='#3498db')
    ax2_twin.set_ylabel('订单数', fontsize=12, color='#e74c3c')
    ax2.set_title('24小时销售趋势', fontsize=14, fontweight='bold')
    ax2.grid(True, alpha=0.3)
    
    # 3. 时间段销售分布
    ax3 = fig.add_subplot(5, 3, 3)
    periods = period_stats.index
    colors_period = ['#f39c12', '#e74c3c', '#3498db', '#2ecc71', '#9b59b6']
    bars = ax3.bar(periods, period_stats['销售额'], color=colors_period, alpha=0.8)
    ax3.set_xlabel('时间段', fontsize=12)
    ax3.set_ylabel('销售额 (元)', fontsize=12)
    ax3.set_title('各时间段销售分布', fontsize=14, fontweight='bold')
    ax3.tick_params(axis='x', rotation=45)
    for bar, val in zip(bars, period_stats['销售额']):
        ax3.text(bar.get_x() + bar.get_width()/2, bar.get_height() + 50,
                f'¥{val:,.0f}', ha='center', va='bottom', fontsize=9)
    
    # 4. 月度销售趋势
    ax4 = fig.add_subplot(5, 3, 4)
    months = monthly_stats.index
    ax4.plot(months, monthly_stats['销售额'], marker='s', linewidth=2, 
             markersize=8, color='#2ecc71', label='销售额')
    ax4.fill_between(months, monthly_stats['销售额'], alpha=0.3, color='#2ecc71')
    ax4.set_xlabel('月份', fontsize=12)
    ax4.set_ylabel('销售额 (元)', fontsize=12)
    ax4.set_title('月度销售趋势', fontsize=14, fontweight='bold')
    ax4.set_xticks(months)
    ax4.grid(True, alpha=0.3)
    
    # 5. 星期销售分布
    ax5 = fig.add_subplot(5, 3, 5)
    week_order = ['Monday', 'Tuesday', 'Wednesday', 'Thursday', 'Friday', 'Saturday', 'Sunday']
    week_cn = ['周一', '周二', '周三', '周四', '周五', '周六', '周日']
    weekly_sorted = weekly_stats.reindex(week_order)
    colors_week = ['#3498db'] * 5 + ['#e74c3c', '#e74c3c']
    bars = ax5.bar(week_cn, weekly_sorted['销售额'], color=colors_week, alpha=0.8)
    ax5.set_xlabel('星期', fontsize=12)
    ax5.set_ylabel('销售额 (元)', fontsize=12)
    ax5.set_title('周销售分布', fontsize=14, fontweight='bold')
    ax5.tick_params(axis='x', rotation=45)
    
    # 6. 商品类别销售占比
    ax6 = fig.add_subplot(5, 3, 6)
    category_data = category_stats['销售额']
    explode = [0.05] * len(category_data)
    ax6.pie(category_data, labels=category_data.index, autopct='%1.1f%%',
            startangle=90, explode=explode, shadow=True,
            colors=plt.cm.Set3(np.linspace(0, 1, len(category_data))))
    ax6.set_title('商品类别销售占比', fontsize=14, fontweight='bold')
    
    # 7. 商品类别销售额对比
    ax7 = fig.add_subplot(5, 3, 7)
    category_sorted = category_stats.sort_values('销售额', ascending=True)
    y_pos = np.arange(len(category_sorted))
    bars = ax7.barh(y_pos, category_sorted['销售额'], color='#9b59b6', alpha=0.8)
    ax7.set_yticks(y_pos)
    ax7.set_yticklabels(category_sorted.index)
    ax7.set_xlabel('销售额 (元)', fontsize=12)
    ax7.set_title('商品类别销售额排行', fontsize=14, fontweight='bold')
    for bar, val in zip(bars, category_sorted['销售额']):
        ax7.text(bar.get_width() + 50, bar.get_y() + bar.get_height()/2,
                f'¥{val:,.0f}', ha='left', va='center', fontsize=9)
    
    # 8. 门店销售对比
    ax8 = fig.add_subplot(5, 3, 8)
    store_sorted = store_stats.sort_values('销售额', ascending=True)
    y_pos = np.arange(len(store_sorted))
    colors_store = plt.cm.viridis(np.linspace(0.2, 0.8, len(store_sorted)))
    bars = ax8.barh(y_pos, store_sorted['销售额'], color=colors_store, alpha=0.8)
    ax8.set_yticks(y_pos)
    ax8.set_yticklabels(store_sorted.index)
    ax8.set_xlabel('销售额 (元)', fontsize=12)
    ax8.set_title('门店销售额排行', fontsize=14, fontweight='bold')
    for bar, val in zip(bars, store_sorted['销售额']):
        ax8.text(bar.get_width() + 50, bar.get_y() + bar.get_height()/2,
                f'¥{val:,.0f}', ha='left', va='center', fontsize=9)
    
    # 9. 门店满意度雷达图
    ax9 = fig.add_subplot(5, 3, 9, projection='polar')
    store_names = store_stats.index.tolist()
    satisfaction_vals = store_stats['平均满意度'].tolist()
    angles = np.linspace(0, 2 * np.pi, len(store_names), endpoint=False).tolist()
    satisfaction_vals += satisfaction_vals[:1]
    angles += angles[:1]
    ax9.plot(angles, satisfaction_vals, 'o-', linewidth=2, color='#e74c3c')
    ax9.fill(angles, satisfaction_vals, alpha=0.25, color='#e74c3c')
    ax9.set_xticks(angles[:-1])
    ax9.set_xticklabels(store_names, size=10)
    ax9.set_ylim(0, 5)
    ax9.set_title('门店满意度对比', fontsize=14, fontweight='bold', pad=20)
    ax9.grid(True)
    
    # 10. 支付方式分布
    ax10 = fig.add_subplot(5, 3, 10)
    payment_data = payment_stats['订单数']
    colors_payment = plt.cm.Pastel1(np.linspace(0, 1, len(payment_data)))
    wedges, texts, autotexts = ax10.pie(payment_data, labels=payment_data.index,
                                         autopct='%1.1f%%', startangle=90,
                                         colors=colors_payment, shadow=True)
    ax10.set_title('支付方式订单分布', fontsize=14, fontweight='bold')
    
    # 11. 顾客类型销售贡献
    ax11 = fig.add_subplot(5, 3, 11)
    customer_data = customer_stats['销售额']
    colors_customer = plt.cm.Spectral(np.linspace(0, 1, len(customer_data)))
    bars = ax11.bar(customer_data.index, customer_data.values, 
                    color=colors_customer, alpha=0.8)
    ax11.set_xlabel('顾客类型', fontsize=12)
    ax11.set_ylabel('销售额 (元)', fontsize=12)
    ax11.set_title('顾客类型销售贡献', fontsize=14, fontweight='bold')
    ax11.tick_params(axis='x', rotation=45)
    for bar, val in zip(bars, customer_data.values):
        ax11.text(bar.get_x() + bar.get_width()/2, bar.get_height() + 50,
                 f'¥{val/1000:.1f}k', ha='center', va='bottom', fontsize=9)
    
    # 12. 会员与非会员对比
    ax12 = fig.add_subplot(5, 3, 12)
    member_labels = ['非会员', '会员']
    member_order_counts = member_stats['订单数'].values
    member_revenue = member_stats['销售额'].values
    
    x = np.arange(len(member_labels))
    width = 0.35
    
    bars1 = ax12.bar(x - width/2, member_order_counts, width, label='订单数', 
                     color='#3498db', alpha=0.8)
    ax12_twin = ax12.twinx()
    bars2 = ax12_twin.bar(x + width/2, member_revenue, width, label='销售额',
                          color='#e74c3c', alpha=0.8)
    
    ax12.set_xlabel('顾客类型', fontsize=12)
    ax12.set_ylabel('订单数', fontsize=12, color='#3498db')
    ax12_twin.set_ylabel('销售额 (元)', fontsize=12, color='#e74c3c')
    ax12.set_title('会员与非会员对比', fontsize=14, fontweight='bold')
    ax12.set_xticks(x)
    ax12.set_xticklabels(member_labels)
    ax12.legend(loc='upper left')
    ax12_twin.legend(loc='upper right')
    
    # 13. 满意度分布
    ax13 = fig.add_subplot(5, 3, 13)
    satisfaction_counts = df['满意度'].value_counts().sort_index()
    colors_sat = ['#e74c3c', '#e67e22', '#f1c40f', '#2ecc71', '#27ae60']
    bars = ax13.bar(satisfaction_counts.index, satisfaction_counts.values,
                    color=colors_sat, alpha=0.8)
    ax13.set_xlabel('满意度评分', fontsize=12)
    ax13.set_ylabel('订单数', fontsize=12)
    ax13.set_title('顾客满意度分布', fontsize=14, fontweight='bold')
    ax13.set_xticks([1, 2, 3, 4, 5])
    for bar, val in zip(bars, satisfaction_counts.values):
        ax13.text(bar.get_x() + bar.get_width()/2, bar.get_height() + 10,
                 str(val), ha='center', va='bottom', fontsize=10)
    
    # 14. 热力图 - 时间段与商品类别
    ax14 = fig.add_subplot(5, 3, 14)
    pivot_data = df.pivot_table(values='实际金额', index='时间段', 
                                columns='商品类别', aggfunc='sum')
    period_order = ['早餐', '午餐', '下午茶', '晚餐', '夜宵']
    pivot_data = pivot_data.reindex(period_order)
    sns.heatmap(pivot_data, annot=True, fmt='.0f', cmap='YlOrRd', 
                ax=ax14, cbar_kws={'label': '销售额 (元)'})
    ax14.set_title('时间段×商品类别销售热力图', fontsize=14, fontweight='bold')
    plt.setp(ax14.get_xticklabels(), rotation=45, ha='right')
    
    # 15. 散点图 - 价格与数量关系
    ax15 = fig.add_subplot(5, 3, 15)
    scatter = ax15.scatter(df['单价'], df['数量'], 
                          c=df['满意度'], cmap='RdYlGn',
                          alpha=0.6, s=50, edgecolors='black', linewidth=0.5)
    ax15.set_xlabel('单价 (元)', fontsize=12)
    ax15.set_ylabel('数量', fontsize=12)
    ax15.set_title('价格-数量-满意度关系', fontsize=14, fontweight='bold')
    cbar = plt.colorbar(scatter, ax=ax15)
    cbar.set_label('满意度', rotation=270, labelpad=15)
    ax15.grid(True, alpha=0.3)
    
    plt.tight_layout(pad=3.0)
    plt.savefig('/workspace/fastfood_analysis_report.png', dpi=300, 
                bbox_inches='tight', facecolor='white')
    print("✓ 可视化报告已保存为: fastfood_analysis_report.png")
    
    # 创建单独的时序分析图
    fig2, axes = plt.subplots(2, 2, figsize=(16, 12))
    
    # 日销售趋势（最近30天）
    df_sorted = df.sort_values('订单日期')
    daily_sales = df_sorted.groupby('订单日期')['实际金额'].sum()
    recent_30 = daily_sales.tail(30)
    
    axes[0, 0].plot(recent_30.index, recent_30.values, linewidth=2, color='#3498db')
    axes[0, 0].fill_between(recent_30.index, recent_30.values, alpha=0.3, color='#3498db')
    axes[0, 0].set_xlabel('日期', fontsize=12)
    axes[0, 0].set_ylabel('销售额 (元)', fontsize=12)
    axes[0, 0].set_title('近30天日销售趋势', fontsize=14, fontweight='bold')
    axes[0, 0].tick_params(axis='x', rotation=45)
    axes[0, 0].grid(True, alpha=0.3)
    
    # 累积销售额
    cumulative_sales = daily_sales.cumsum()
    axes[0, 1].plot(cumulative_sales.index, cumulative_sales.values / 10000, 
                    linewidth=2, color='#2ecc71')
    axes[0, 1].fill_between(cumulative_sales.index, cumulative_sales.values / 10000,
                           alpha=0.3, color='#2ecc71')
    axes[0, 1].set_xlabel('日期', fontsize=12)
    axes[0, 1].set_ylabel('累积销售额 (万元)', fontsize=12)
    axes[0, 1].set_title('年度累积销售趋势', fontsize=14, fontweight='bold')
    axes[0, 1].tick_params(axis='x', rotation=45)
    axes[0, 1].grid(True, alpha=0.3)
    
    # 周末 vs 工作日对比
    weekend_vs_weekday = df.groupby('是否周末').agg({
        '实际金额': ['sum', 'mean', 'count']
    })
    weekend_vs_weekday.columns = ['总销售额', '客单价', '订单数']
    
    x = np.arange(2)
    labels = ['工作日', '周末']
    width = 0.25
    
    axes[1, 0].bar(x - width, weekend_vs_weekday['订单数'], width, 
                   label='订单数', color='#3498db', alpha=0.8)
    axes[1, 0].bar(x, weekend_vs_weekday['总销售额']/100, width,
                   label='销售额(/100)', color='#e74c3c', alpha=0.8)
    axes[1, 0].bar(x + width, weekend_vs_weekday['客单价'], width,
                   label='客单价', color='#2ecc71', alpha=0.8)
    axes[1, 0].set_xlabel('日期类型', fontsize=12)
    axes[1, 0].set_ylabel('数值', fontsize=12)
    axes[1, 0].set_title('周末与工作日的对比', fontsize=14, fontweight='bold')
    axes[1, 0].set_xticks(x)
    axes[1, 0].set_xticklabels(labels)
    axes[1, 0].legend()
    axes[1, 0].grid(True, alpha=0.3, axis='y')
    
    # 会员消费趋势（按月）
    member_monthly = df.groupby(['月份', '是否会员'])['实际金额'].sum().unstack()
    member_monthly.plot(kind='bar', ax=axes[1, 1], color=['#95a5a6', '#3498db'],
                        alpha=0.8, width=0.8)
    axes[1, 1].set_xlabel('月份', fontsize=12)
    axes[1, 1].set_ylabel('销售额 (元)', fontsize=12)
    axes[1, 1].set_title('会员与非会员月度销售对比', fontsize=14, fontweight='bold')
    axes[1, 1].legend(['非会员', '会员'])
    axes[1, 1].tick_params(axis='x', rotation=0)
    axes[1, 1].grid(True, alpha=0.3, axis='y')
    
    plt.tight_layout()
    plt.savefig('/workspace/fastfood_time_analysis.png', dpi=300,
                bbox_inches='tight', facecolor='white')
    print("✓ 时序分析报告已保存为: fastfood_time_analysis.png")
    
    print("✓ 所有可视化图表生成完成")


def main():
    """
    主函数：执行完整的数据分析与可视化流程
    """
    print("=" * 60)
    print("快餐订单数据分析与可视化系统".center(60))
    print("=" * 60)
    
    # 1. 生成模拟数据
    df_raw = generate_mock_data(num_orders=1000)
    
    # 2. 数据清洗
    df_clean = data_cleaning(df_raw)
    
    # 3. 保存清洗后的数据
    df_clean.to_csv('/workspace/fastfood_orders_cleaned.csv', index=False, encoding='utf-8-sig')
    print("\n✓ 清洗后的数据已保存为: fastfood_orders_cleaned.csv")
    
    # 4. 执行各项分析
    overview = analyze_sales_overview(df_clean)
    hourly_stats, period_stats, monthly_stats, weekly_stats = analyze_by_time(df_clean)
    category_stats = analyze_by_category(df_clean)
    store_stats = analyze_by_store(df_clean)
    payment_stats = analyze_by_payment(df_clean)
    customer_stats, member_stats = analyze_customer_behavior(df_clean)
    
    # 5. 生成可视化图表
    create_visualizations(df_clean, overview, hourly_stats, period_stats, 
                         monthly_stats, weekly_stats, category_stats, 
                         store_stats, payment_stats, customer_stats, member_stats)
    
    # 6. 生成分析摘要报告
    print("\n" + "=" * 60)
    print("分析摘要报告".center(60))
    print("=" * 60)
    
    print("\n【关键发现】")
    top_category = category_stats.index[0]
    top_store = store_stats.index[0]
    peak_period = period_stats['销售额'].idxmax()
    peak_hour = hourly_stats['销售额'].idxmax()
    
    print(f"1. 最受欢迎的商品类别: {top_category}")
    print(f"2. 销售额最高的门店: {top_store}")
    print(f"3. 销售高峰时段: {peak_period} ({peak_hour}:00)")
    print(f"4. 会员订单占比: {(df_clean['是否会员'].sum() / len(df_clean) * 100):.1f}%")
    print(f"5. 平均顾客满意度: {overview['平均满意度']}/5.0")
    
    print("\n【业务建议】")
    print("1. 在销售高峰时段增加人手和库存准备")
    print("2. 针对畅销商品类别推出组合套餐")
    print("3. 加强会员体系建设，提升会员复购率")
    print("4. 关注低满意度门店，改进服务质量")
    print("5. 优化低峰时段的促销策略")
    
    print("\n" + "=" * 60)
    print("分析完成！".center(60))
    print("=" * 60)
    print("\n生成的文件:")
    print("  - fastfood_orders_cleaned.csv (清洗后的数据)")
    print("  - fastfood_analysis_report.png (综合可视化报告)")
    print("  - fastfood_time_analysis.png (时序分析报告)")
    print("=" * 60)


if __name__ == "__main__":
    main()
