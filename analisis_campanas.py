import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns

# Configurar estilo
sns.set_style("whitegrid")
plt.rcParams['figure.figsize'] = (12, 6)

# Leer el archivo CSV
df = pd.read_csv('datos_sinteticos.csv')

print("="*80)
print("ANÁLISIS COMPLETO DE DATOS - datos_sinteticos.csv")
print("="*80)

# 1. Información básica
print("\n1. INFORMACIÓN GENERAL DEL DATASET")
print("-" * 80)
print(f"Número de filas: {len(df)}")
print(f"Número de columnas: {len(df.columns)}")
print(f"\nNombres de columnas:")
for i, col in enumerate(df.columns, 1):
    print(f"  {i:2d}. {col}")

# 2. Tipos de datos
print("\n2. TIPOS DE DATOS")
print("-" * 80)
print(df.dtypes)

# 3. Valores faltantes
print("\n3. VALORES FALTANTES")
print("-" * 80)
missing = df.isnull().sum()
if missing.sum() == 0:
    print("✓ No hay valores faltantes en el dataset")
else:
    print(missing[missing > 0])

# 4. Estadísticas descriptivas
print("\n4. ESTADÍSTICAS DESCRIPTIVAS")
print("-" * 80)
print(df.describe().round(2))

# 5. Plataformas
print("\n5. DISTRIBUCIÓN POR PLATAFORMA")
print("-" * 80)
plataformas = df['plataforma'].value_counts()
print(plataformas)
print(f"\nProporción (%)")
print((df['plataforma'].value_counts(normalize=True) * 100).round(2))

# 6. Tipo de campaña
print("\n6. DISTRIBUCIÓN POR TIPO DE CAMPAÑA")
print("-" * 80)
tipo_campana = df['tipo_campana'].value_counts()
print(tipo_campana)

# 7. Audiencia objetivo
print("\n7. DISTRIBUCIÓN POR AUDIENCIA OBJETIVO")
print("-" * 80)
audiencia = df['audiencia_objetivo'].value_counts()
print(audiencia)

# 8. Métricas clave por plataforma
print("\n8. MÉTRICAS PROMEDIO POR PLATAFORMA")
print("-" * 80)
metricas_plataforma = df.groupby('plataforma')[['presupuesto_diario', 'impresiones', 'clicks', 'conversiones', 'ctr', 'conversion_rate', 'cpc', 'cpa', 'roas']].mean().round(2)
print(metricas_plataforma)

# 9. Rendimiento por tipo de campaña
print("\n9. ROAS PROMEDIO POR TIPO DE CAMPAÑA")
print("-" * 80)
roas_tipo = df.groupby('tipo_campana')[['roas', 'revenue_generado', 'costo_total', 'conversiones']].mean().round(2)
print(roas_tipo)

# 10. Análisis de conversiones
print("\n10. ANÁLISIS DE CONVERSIONES")
print("-" * 80)
print(f"Total de conversiones: {df['conversiones'].sum():.0f}")
print(f"Conversión promedio por campaña: {df['conversiones'].mean():.1f}")
print(f"Tasa de conversión promedio: {df['conversion_rate'].mean():.2f}%")
print(f"Tasa de conversión mínima: {df['conversion_rate'].min():.2f}%")
print(f"Tasa de conversión máxima: {df['conversion_rate'].max():.2f}%")

# 11. ROI
print("\n11. ANÁLISIS DE RETORNO (ROI)")
print("-" * 80)
revenue_total = df['revenue_generado'].sum()
costo_total = df['costo_total'].sum()
ganancia = revenue_total - costo_total

print(f"Revenue total generado: ${revenue_total:,.2f}")
print(f"Costo total: ${costo_total:,.2f}")
print(f"Ganancia neta: ${ganancia:,.2f}")
print(f"ROAS promedio: {df['roas'].mean():.2f}")
print(f"ROAS mínimo: {df['roas'].min():.2f}")
print(f"ROAS máximo: {df['roas'].max():.2f}")
print(f"Margen de ganancia: {(ganancia/revenue_total)*100:.2f}%")

# 12. Estadísticas por audiencia
print("\n12. PERFORMANCE POR AUDIENCIA OBJETIVO")
print("-" * 80)
perf_audiencia = df.groupby('audiencia_objetivo')[['conversiones', 'conversion_rate', 'roas', 'cpa']].mean().round(2)
print(perf_audiencia)

# 13. CTR y Engagement
print("\n13. ANÁLISIS DE CTR Y ENGAGEMENT")
print("-" * 80)
print(f"CTR promedio: {df['ctr'].mean():.2f}%")
print(f"CTR máximo: {df['ctr'].max():.2f}%")
print(f"CTR mínimo: {df['ctr'].min():.2f}%")
print(f"\nEngagement Rate promedio: {df['engagement_rate'].mean():.2f}%")
print(f"Engagement Rate máximo: {df['engagement_rate'].max():.2f}%")
print(f"Engagement Rate mínimo: {df['engagement_rate'].min():.2f}%")

# 14. Tiempo de conversión
print("\n14. ANÁLISIS DE TIEMPO DE CONVERSIÓN")
print("-" * 80)
print(f"Tiempo promedio de conversión: {df['tiempo_conversion_hrs'].mean():.1f} horas")
print(f"Tiempo mínimo de conversión: {df['tiempo_conversion_hrs'].min():.1f} horas")
print(f"Tiempo máximo de conversión: {df['tiempo_conversion_hrs'].max():.1f} horas")

# 15. Presupuesto
print("\n15. ANÁLISIS DE PRESUPUESTO")
print("-" * 80)
print(f"Presupuesto diario total promedio: ${df['presupuesto_diario'].sum():,.2f}")
print(f"Presupuesto diario promedio por campaña: ${df['presupuesto_diario'].mean():,.2f}")
print(f"Presupuesto máximo: ${df['presupuesto_diario'].max():,.2f}")
print(f"Presupuesto mínimo: ${df['presupuesto_diario'].min():,.2f}")

print("\n" + "="*80)

# GRÁFICOS
print("\nGenerando gráficos...")

# Gráfico 1: ROAS por Plataforma
fig, axes = plt.subplots(2, 2, figsize=(14, 10))
fig.suptitle('Análisis de Campañas Publicitarias', fontsize=16, fontweight='bold')

# ROAS por Plataforma
roas_plat = df.groupby('plataforma')['roas'].mean().sort_values(ascending=False)
axes[0, 0].bar(roas_plat.index, roas_plat.values, color='steelblue')
axes[0, 0].set_title('ROAS Promedio por Plataforma')
axes[0, 0].set_ylabel('ROAS')
axes[0, 0].axhline(y=df['roas'].mean(), color='r', linestyle='--', label='Promedio General')
axes[0, 0].legend()
axes[0, 0].tick_params(axis='x', rotation=45)

# Distribución de Plataformas
plat_counts = df['plataforma'].value_counts()
axes[0, 1].pie(plat_counts.values, labels=plat_counts.index, autopct='%1.1f%%', startangle=90)
axes[0, 1].set_title('Distribución de Campañas por Plataforma')

# Conversiones por Tipo de Campaña
conv_tipo = df.groupby('tipo_campana')['conversiones'].sum().sort_values(ascending=False)
axes[1, 0].barh(conv_tipo.index, conv_tipo.values, color='salmon')
axes[1, 0].set_title('Total de Conversiones por Tipo de Campaña')
axes[1, 0].set_xlabel('Conversiones')

# Presupuesto vs Revenue
scatter = axes[1, 1].scatter(df['costo_total'], df['revenue_generado'], 
                             s=df['conversiones']*5, alpha=0.6, c=df['roas'], 
                             cmap='viridis')
axes[1, 1].set_title('Costo vs Revenue (tamaño=Conversiones)')
axes[1, 1].set_xlabel('Costo Total ($)')
axes[1, 1].set_ylabel('Revenue Generado ($)')
cbar = plt.colorbar(scatter, ax=axes[1, 1])
cbar.set_label('ROAS')

plt.tight_layout()
plt.savefig('analisis_campanas.png', dpi=300, bbox_inches='tight')
print("✓ Gráfico guardado como 'analisis_campanas.png'")
plt.show()

# Gráfico 2: Tasa de Conversión por Plataforma
fig, ax = plt.subplots(figsize=(10, 6))
df_sorted = df.sort_values('conversion_rate', ascending=False)
colors = ['#2ecc71' if x > df['conversion_rate'].mean() else '#e74c3c' 
          for x in df_sorted['conversion_rate']]
ax.bar(range(len(df_sorted)), df_sorted['conversion_rate'], color=colors)
ax.set_title('Tasa de Conversión por Campaña', fontsize=14, fontweight='bold')
ax.set_ylabel('Tasa de Conversión (%)')
ax.set_xlabel('Campaña ID')
ax.set_xticks(range(len(df_sorted)))
ax.set_xticklabels(df_sorted['campana_id'], rotation=45, ha='right')
ax.axhline(y=df['conversion_rate'].mean(), color='blue', linestyle='--', 
           label=f'Promedio: {df["conversion_rate"].mean():.2f}%')
ax.legend()
plt.tight_layout()
plt.savefig('conversion_rate_por_campana.png', dpi=300, bbox_inches='tight')
print("✓ Gráfico guardado como 'conversion_rate_por_campana.png'")
plt.show()

print("\n✓ Análisis completado exitosamente")
