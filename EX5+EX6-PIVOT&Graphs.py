import plotly.express as px
import pandas as pd
import seaborn as sns
from matplotlib import pyplot as plt
import matplotlib.cm as cm
import matplotlib.colors as mcolors
df = pd.read_csv("Cleaned_Superstore.csv")

pivot1 = df.pivot_table(index='Category',columns='Sub-Category',values='Profit',aggfunc='mean')
print(pivot1.to_string())

pivot2 = df.pivot_table(index='Segment', columns='Sub-Category', values='Profit', aggfunc='sum')
print(pivot2.to_string())

pivot3 = df.pivot_table(index='State', columns='Category', values='Quantity', aggfunc='sum')
print(pivot3.to_string())

plt.figure(figsize=(12,6))
sns.heatmap(pivot1,annot =True, fmt =".1f",cmap="YlGnBu")
plt.title("Average Profit by Category and Sub-Category")
plt.xlabel("Sub-Category")
plt.ylabel("Category")
plt.tight_layout()
plt.show()




pivot2 = df.pivot_table(index='Segment', columns='Sub-Category', values='Profit', aggfunc='sum')
sales_pivot = df.pivot_table(index='Segment', columns='Sub-Category', values='Sales', aggfunc='sum')
plot_df = pivot2.reset_index().melt(id_vars='Segment', var_name='Sub-Category', value_name='Profit')
plot_df['Sales'] = sales_pivot.reset_index().melt(id_vars='Segment', var_name='Sub-Category', value_name='Sales')['Sales']

norm = mcolors.Normalize(vmin=plot_df['Profit'].min(), vmax=plot_df['Profit'].max())
cmap = cm.coolwarm

# Step 5: Plot
plt.figure(figsize=(14, 7))
scatter = plt.scatter(
    x=plot_df['Sub-Category'],
    y=plot_df['Segment'],
    s=plot_df['Sales'] / 100,  # scale size down
    c=plot_df['Profit'],
    cmap=cmap,
    norm=norm,
    alpha=0.8,
    edgecolor='black'
)

plt.xticks(rotation=45)
plt.title('Profit and Sales Volume by Sub-Category and Segment (Using Pivot2)')


cbar = plt.colorbar(scatter)
cbar.set_label('Profit')

S
plt.subplots_adjust(bottom=0.25)
plt.show()






pivot3_reset = pivot3.reset_index().melt(id_vars="State",var_name="Category",value_name="Quantity")
fig = px.treemap(pivot3_reset,path=['State','Category'],values='Quantity',title='Quantity Sold by State and Category')
fig.show()
