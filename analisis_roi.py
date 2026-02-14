import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
import numpy as np

# Configurar estilo
sns.set_style("whitegrid")
plt.rcParams['figure.figsize'] = (16, 12)

# Leer el archivo CSV
df = pd.read_csv('datos_sinteticos.csv')

print("="*80)
print("ANALISIS DE ROI - CAMPANAS PUBLICITARIAS")
print("="*80)

# Crear figura con múltiples gráficos de ROI
fig = plt.figure(figsize=(16, 12))
gs = fig.add_gridspec(3, 2, hspace=0.3, wspace=0.3)

# 1. ROAS por Plataforma (gráfico de barras)
ax1 = fig.add_subplot(gs[0, 0])
roas_plat = df.groupby('plataforma')['roas'].mean().sort_values(ascending=False)
colors1 = ['#27ae60' if x > df['roas'].mean() else '#e74c3c' for x in roas_plat.values]
bars1 = ax1.bar(range(len(roas_plat)), roas_plat.values, color=colors1, edgecolor='black', linewidth=1.5)
ax1.set_title('ROAS Promedio por Plataforma', fontsize=12, fontweight='bold')
ax1.set_ylabel('ROAS (Return on Ad Spend)', fontsize=10)
ax1.set_xticks(range(len(roas_plat)))
ax1.set_xticklabels(roas_plat.index, rotation=45, ha='right')
ax1.axhline(y=df['roas'].mean(), color='blue', linestyle='--', linewidth=2, label=f'Promedio: {df["roas"].mean():.2f}')
ax1.legend(fontsize=9)
ax1.grid(axis='y', alpha=0.3)

# Agregar valores en las barras
for i, (bar, val) in enumerate(zip(bars1, roas_plat.values)):
    ax1.text(bar.get_x() + bar.get_width()/2, bar.get_height() + 0.2, 
            f'{val:.2f}x', ha='center', va='bottom', fontweight='bold', fontsize=9)

# 2. ROAS por Tipo de Campaña
ax2 = fig.add_subplot(gs[0, 1])
roas_tipo = df.groupby('tipo_campana')['roas'].mean().sort_values(ascending=False)
colors2 = ['#3498db' if x > df['roas'].mean() else '#e67e22' for x in roas_tipo.values]
bars2 = ax2.barh(range(len(roas_tipo)), roas_tipo.values, color=colors2, edgecolor='black', linewidth=1.5)
ax2.set_title('ROAS Promedio por Tipo de Campaña', fontsize=12, fontweight='bold')
ax2.set_xlabel('ROAS', fontsize=10)
ax2.set_yticks(range(len(roas_tipo)))
ax2.set_yticklabels(roas_tipo.index)
ax2.axvline(x=df['roas'].mean(), color='blue', linestyle='--', linewidth=2, label=f'Promedio: {df["roas"].mean():.2f}')
ax2.legend(fontsize=9)
ax2.grid(axis='x', alpha=0.3)

# Agregar valores en las barras
for i, (bar, val) in enumerate(zip(bars2, roas_tipo.values)):
    ax2.text(bar.get_width() + 0.2, bar.get_y() + bar.get_height()/2, 
            f'{val:.2f}x', ha='left', va='center', fontweight='bold', fontsize=9)

# 3. Costo vs Revenue (scatter plot)
ax3 = fig.add_subplot(gs[1, 0])
scatter = ax3.scatter(df['costo_total'], df['revenue_generado'], 
                     s=df['roas']*100, alpha=0.6, c=df['roas'], 
                     cmap='RdYlGn', edgecolors='black', linewidth=1.5)
ax3.set_title('Costo vs Revenue (tamano=ROAS)', fontsize=12, fontweight='bold')
ax3.set_xlabel('Costo Total ($)', fontsize=10)
ax3.set_ylabel('Revenue Generado ($)', fontsize=10)

# Agregar línea de equilibrio
min_cost = df['costo_total'].min()
max_cost = df['costo_total'].max()
ax3.plot([min_cost, max_cost], [min_cost, max_cost], 'k--', linewidth=2, label='Punto de equilibrio (1:1)')
ax3.legend(fontsize=9)
ax3.grid(True, alpha=0.3)

cbar = plt.colorbar(scatter, ax=ax3)
cbar.set_label('ROAS', fontsize=10)

# 4. Ganancia Neta por Campaña
ax4 = fig.add_subplot(gs[1, 1])
df['ganancia_neta'] = df['revenue_generado'] - df['costo_total']
df_sorted = df.sort_values('ganancia_neta', ascending=False)
colors4 = ['#27ae60' if x > 0 else '#e74c3c' for x in df_sorted['ganancia_neta']]
bars4 = ax4.barh(range(len(df_sorted)), df_sorted['ganancia_neta'], color=colors4, edgecolor='black', linewidth=1)
ax4.set_title('Ganancia Neta por Campaña', fontsize=12, fontweight='bold')
ax4.set_xlabel('Ganancia Neta ($)', fontsize=10)
ax4.set_yticks(range(len(df_sorted)))
ax4.set_yticklabels([f"{cid[:8]}..." for cid in df_sorted['campana_id']], fontsize=8)
ax4.axvline(x=0, color='black', linestyle='-', linewidth=2)
ax4.grid(axis='x', alpha=0.3)

# Agregar valores en las barras
for i, (bar, val) in enumerate(zip(bars4, df_sorted['ganancia_neta'])):
    ax4.text(bar.get_width() + 200, bar.get_y() + bar.get_height()/2, 
            f'${val:,.0f}', ha='left', va='center', fontsize=8)

# 5. CPA vs Conversiones
ax5 = fig.add_subplot(gs[2, 0])
scatter2 = ax5.scatter(df['cpa'], df['conversiones'], 
                      s=df['conversion_rate']*10, alpha=0.6, c=df['roas'], 
                      cmap='viridis', edgecolors='black', linewidth=1.5)
ax5.set_title('CPA vs Conversiones (tamano=Conversion Rate)', fontsize=12, fontweight='bold')
ax5.set_xlabel('CPA - Costo por Adquisicion ($)', fontsize=10)
ax5.set_ylabel('Numero de Conversiones', fontsize=10)
ax5.grid(True, alpha=0.3)

cbar2 = plt.colorbar(scatter2, ax=ax5)
cbar2.set_label('ROAS', fontsize=10)

# 6. Resumen de ROI por Plataforma (tabla)
ax6 = fig.add_subplot(gs[2, 1])
ax6.axis('tight')
ax6.axis('off')

# Crear tabla con datos de ROI
resumen_roi = df.groupby('plataforma').agg({
    'costo_total': 'sum',
    'revenue_generado': 'sum',
    'roas': 'mean',
    'conversion_rate': 'mean'
}).round(2)

resumen_roi['ganancia'] = resumen_roi['revenue_generado'] - resumen_roi['costo_total']
resumen_roi['roi_%'] = ((resumen_roi['ganancia'] / resumen_roi['costo_total']) * 100).round(2)

# Reordenar columnas
resumen_roi = resumen_roi[['costo_total', 'revenue_generado', 'ganancia', 'roi_%', 'roas', 'conversion_rate']]

# Crear tabla
table_data = []
table_data.append(['Plataforma', 'Costo ($)', 'Revenue ($)', 'Ganancia ($)', 'ROI (%)', 'ROAS', 'Conv. Rate (%)'])
for plat, row in resumen_roi.iterrows():
    table_data.append([
        plat,
        f"${row['costo_total']:,.0f}",
        f"${row['revenue_generado']:,.0f}",
        f"${row['ganancia']:,.0f}",
        f"{row['roi_%']:.1f}%",
        f"{row['roas']:.2f}x",
        f"{row['conversion_rate']:.2f}%"
    ])

table = ax6.table(cellText=table_data, cellLoc='center', loc='center',
                 colWidths=[0.15, 0.12, 0.15, 0.15, 0.12, 0.12, 0.12])
table.auto_set_font_size(False)
table.set_fontsize(9)
table.scale(1, 2)

# Colorear header
for i in range(len(table_data[0])):
    table[(0, i)].set_facecolor('#34495e')
    table[(0, i)].set_text_props(weight='bold', color='white')

# Colorear filas alternadas
for i in range(1, len(table_data)):
    color = '#ecf0f1' if i % 2 == 0 else 'white'
    for j in range(len(table_data[0])):
        table[(i, j)].set_facecolor(color)

ax6.set_title('Resumen de ROI por Plataforma', fontsize=12, fontweight='bold', pad=20)

# Título principal
fig.suptitle('Analisis Completo de ROI - Campanas Publicitarias', 
            fontsize=16, fontweight='bold', y=0.995)

plt.savefig('analisis_roi.png', dpi=300, bbox_inches='tight')
print("Grafico ROI guardado como 'analisis_roi.png'")

# SALIDA DE CONSOLA
print("\n" + "="*80)
print("RESUMEN DE ROI")
print("="*80)

revenue_total = df['revenue_generado'].sum()
costo_total = df['costo_total'].sum()
ganancia_total = revenue_total - costo_total
roi_total = (ganancia_total / costo_total) * 100

print(f"\nROI GENERAL:")
print(f"  Revenue Total:     ${revenue_total:,.2f}")
print(f"  Costo Total:       ${costo_total:,.2f}")
print(f"  Ganancia Neta:     ${ganancia_total:,.2f}")
print(f"  ROI Total:         {roi_total:.2f}%")
print(f"  ROAS Promedio:     {df['roas'].mean():.2f}x")

print(f"\nROI POR PLATAFORMA:")
for plat in df['plataforma'].unique():
    df_plat = df[df['plataforma'] == plat]
    costo = df_plat['costo_total'].sum()
    revenue = df_plat['revenue_generado'].sum()
    ganancia = revenue - costo
    roi = (ganancia / costo) * 100
    roas = df_plat['roas'].mean()
    
    print(f"\n  {plat}:")
    print(f"    Costo:    ${costo:,.2f}")
    print(f"    Revenue:  ${revenue:,.2f}")
    print(f"    Ganancia: ${ganancia:,.2f}")
    print(f"    ROI:      {roi:.2f}%")
    print(f"    ROAS:     {roas:.2f}x")

print(f"\nMEJOR DESEMPENIO:")
mejor_roas = df.loc[df['roas'].idxmax()]
print(f"  Mayor ROAS: {mejor_roas['campana_id']} ({mejor_roas['roas']:.2f}x) - {mejor_roas['plataforma']}")

peor_roas = df.loc[df['roas'].idxmin()]
print(f"  Menor ROAS: {peor_roas['campana_id']} ({peor_roas['roas']:.2f}x) - {peor_roas['plataforma']}")

mejor_ganancia = df.loc[df['ganancia_neta'].idxmax()]
print(f"  Mayor Ganancia: {mejor_ganancia['campana_id']} (${mejor_ganancia['ganancia_neta']:,.2f})")

print("\n" + "="*80)
print("Grafico completado exitosamente!")
print("="*80)

plt.show()
