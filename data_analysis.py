import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
from datetime import datetime

print(f"Analysis started at: {datetime.now()}")

# Load the dataset
df = pd.read_csv('All_Diets.csv')
print(f"Dataset loaded: {len(df)} recipes found")
print(f"Columns: {df.columns.tolist()}")

# Display first few rows
print("\nFirst 5 rows:")
print(df.head())

# === DATA CLEANING ===
print("\n" + "="*50)
print("DATA CLEANING")
print("="*50)

# Check for missing values
print("\nMissing values before cleaning:")
print(df.isnull().sum())

# Fill missing values with 0 for nutritional columns
nutrition_cols = ['Protein(g)', 'Carbs(g)', 'Fat(g)']
df[nutrition_cols] = df[nutrition_cols].fillna(0)

# Verify no missing values remain
print("\nMissing values after cleaning:")
print(df.isnull().sum())

# === CALCULATIONS ===
print("\n" + "="*50)
print("CALCULATIONS")
print("="*50)

# Calculate average macronutrients for each diet type
avg_macros = df.groupby('Diet_type')[['Protein(g)', 'Carbs(g)', 'Fat(g)']].mean()
print("\nAverage Macronutrients by Diet Type:")
print(avg_macros.round(2))

# Find diet type with highest protein content
highest_protein_diet = avg_macros['Protein(g)'].idxmax()
highest_protein_value = avg_macros['Protein(g)'].max()
print(f"\n🏆 Diet type with highest average protein: {highest_protein_diet} ({highest_protein_value:.2f}g)")

# Top 5 protein-rich recipes for each diet type
top_protein = df.groupby('Diet_type').apply(
    lambda x: x.nlargest(5, 'Protein(g)')[['Diet_type', 'Recipe_name', 'Protein(g)', 'Cuisine_type']]
).reset_index(drop=True)
print("\n📊 Top 5 Protein-Rich Recipes per Diet Type:")
print(top_protein.to_string())

# Most common cuisines for each diet type
print("\n🍽️ Most common cuisines for each diet type:")
for diet in df['Diet_type'].unique():
    top_cuisine = df[df['Diet_type'] == diet]['Cuisine_type'].mode()
    if len(top_cuisine) > 0:
        print(f"  {diet}: {top_cuisine.iloc[0]}")

# Add new metrics (Protein-to-Carbs and Carbs-to-Fat ratios)
# Avoid division by zero
df['Protein_to_Carbs_ratio'] = df.apply(
    lambda row: row['Protein(g)'] / row['Carbs(g)'] if row['Carbs(g)'] > 0 else 0, axis=1
)
df['Carbs_to_Fat_ratio'] = df.apply(
    lambda row: row['Carbs(g)'] / row['Fat(g)'] if row['Fat(g)'] > 0 else 0, axis=1
)

print("\n📐 New metrics added (sample):")
print(df[['Recipe_name', 'Protein_to_Carbs_ratio', 'Carbs_to_Fat_ratio']].head(10))

# === VISUALIZATIONS ===
print("\n" + "="*50)
print("GENERATING VISUALIZATIONS")
print("="*50)

# 1. Bar chart - Average Protein by Diet Type
plt.figure(figsize=(10, 6))
sns.barplot(x=avg_macros.index, y=avg_macros['Protein(g)'], palette='viridis')
plt.title('Average Protein Content by Diet Type', fontsize=14)
plt.xlabel('Diet Type')
plt.ylabel('Average Protein (grams)')
plt.xticks(rotation=45)
plt.tight_layout()
plt.savefig('avg_protein_by_diet.png')
print("✅ Saved: avg_protein_by_diet.png")

# 2. Bar chart - All macronutrients comparison
avg_macros.plot(kind='bar', figsize=(12, 6))
plt.title('Average Macronutrients by Diet Type', fontsize=14)
plt.xlabel('Diet Type')
plt.ylabel('Average Grams')
plt.xticks(rotation=45)
plt.legend(title='Macronutrient')
plt.tight_layout()
plt.savefig('avg_macros_comparison.png')
print("✅ Saved: avg_macros_comparison.png")

# 3. Heatmap - Relationship between macronutrients
plt.figure(figsize=(8, 6))
correlation = df[['Protein(g)', 'Carbs(g)', 'Fat(g)']].corr()
sns.heatmap(correlation, annot=True, cmap='coolwarm', center=0, fmt='.2f')
plt.title('Correlation Between Macronutrients')
plt.tight_layout()
plt.savefig('macronutrient_heatmap.png')
print("✅ Saved: macronutrient_heatmap.png")

# 4. Scatter plot - Top protein recipes across cuisines
plt.figure(figsize=(14, 7))
top_50_protein = df.nlargest(50, 'Protein(g)')
sns.scatterplot(data=top_50_protein, x='Cuisine_type', y='Protein(g)', 
                hue='Diet_type', size='Fat(g)', sizes=(20, 300), alpha=0.7)
plt.title('Top 50 Protein-Rich Recipes by Cuisine', fontsize=14)
plt.xticks(rotation=45, ha='right')
plt.legend(bbox_to_anchor=(1.05, 1), loc='upper left')
plt.tight_layout()
plt.savefig('top_protein_scatter.png')
print("✅ Saved: top_protein_scatter.png")

print(f"\n" + "="*50)
print(f"✅ Analysis completed at: {datetime.now()}")
print("="*50)
