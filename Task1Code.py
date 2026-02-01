import pandas as pd
import seaborn as sns
import matplotlib.pyplot as plt

# 1. Load Dataset
try:
    df = pd.read_csv('SampleSuperstore.csv', encoding='windows-1252')
except:
    df = pd.read_csv('SampleSuperstore.csv')

# 2. Executive Analytics
total_sales = df['Sales'].sum()
total_profit = df['Profit'].sum()

print(f"\n--- EXECUTIVE REPORT ---")
print(f"Total Sales: ${total_sales:,.2f}")
print(f"Total Profit: ${total_profit:,.2f}")

# 3. Fixing the Layout (No Overlapping)
sns.set_theme(style="whitegrid")
fig, axes = plt.subplots(2, 2, figsize=(16, 12)) 

# Adjusting spacing between subplots to prevent overlapping
plt.subplots_adjust(left=0.1, bottom=0.1, right=0.9, top=0.9, wspace=0.3, hspace=0.4)

fig.suptitle('GLOBAL SALES INTELLIGENCE DASHBOARD', fontsize=22, fontweight='bold', y=0.98)

# --- Chart 1: Market Density Heatmap ---
pivot = df.pivot_table(index='Category', columns='Region', values='Sales', aggfunc='sum')
sns.heatmap(pivot, annot=True, fmt=".0f", cmap="YlGnBu", ax=axes[0,0], cbar_kws={'label': 'Revenue'})
axes[0,0].set_title('Market Density: Category vs Region', pad=15)

# --- Chart 2: Profit Margin % by Category ---
cat_analysis = df.groupby('Category').agg({'Sales':'sum', 'Profit':'sum'})
cat_analysis['Margin %'] = (cat_analysis['Profit'] / cat_analysis['Sales']) * 100
sns.barplot(x=cat_analysis.index, y='Margin %', data=cat_analysis, hue=cat_analysis.index, palette='viridis', ax=axes[0,1], legend=False)
axes[0,1].set_title('Operating Profit Margin (%)', pad=15)

# --- Chart 3: Regional Sales Distribution ---
sns.boxplot(x='Region', y='Sales', data=df[df['Sales'] < 500], hue='Region', palette='Set2', ax=axes[1,0], legend=False)
axes[1,0].set_title('Regional Sales Distribution', pad=15)

# --- Chart 4: Segment wise Revenue Share ---
segment_sales = df.groupby('Segment')['Sales'].sum()
axes[1,1].pie(segment_sales, labels=segment_sales.index, autopct='%1.1f%%', startangle=140, colors=sns.color_palette('pastel'))
axes[1,1].set_title('Revenue Contribution by Segment', pad=15)

# 4. Final Export
plt.savefig('Executive_Final_Dashboard.png', dpi=300, bbox_inches='tight')
print("\n[SUCCESS] Dashboard saved without overlapping as 'Executive_Final_Dashboard.png'")
plt.show()
