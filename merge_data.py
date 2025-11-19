import pandas as pd
import plotly.graph_objects as go
import os
import sys

# --- 1. Tentukan Path ---
# Menggunakan path absolut, sama seperti skrip sebelumnya
SCRIPT_DIR = os.path.dirname(os.path.abspath(__file__))
MERGED_FILE_PATH = os.path.join(SCRIPT_DIR, 'btc_vs_fed_rate_merged.csv')

try:
    # --- 2. Muat 'master data' yang sudah digabung ---
    df = pd.read_csv(MERGED_FILE_PATH)
    print(f"Berhasil memuat data gabungan: {MERGED_FILE_PATH}")
except FileNotFoundError:
    print(f"Error: File '{MERGED_FILE_PATH}' tidak ditemukan.", file=sys.stderr)
    print("Pastikan kamu sudah menjalankan skrip 'merge_data.py' sebelumnya dengan sukses.", file=sys.stderr)
    sys.exit(1)
except Exception as e:
    print(f"Error saat memuat CSV: {e}", file=sys.stderr)
    sys.exit(1)

# --- 3. Hitung Korelasi (dari framework PDF kamu) ---
# Kita hanya perlu 2 kolom numerik untuk ini
if 'close' in df.columns and 'DFEDTARU' in df.columns:
    # Hitung korelasi Pearson
    correlation_matrix = df[['close', 'DFEDTARU']].corr(method='pearson')
    
    # Ambil nilai korelasi spesifik
    correlation_value = correlation_matrix.loc['close', 'DFEDTARU']
    
    print("\n--- Analisis Korelasi (Pearson) ---")
    print(correlation_matrix)
    print("\n-------------------------------------")
    print(f"Nilai Korelasi antara 'close' (BTC) dan 'DFEDTARU' (Fed Rate): {correlation_value:.4f}")
    print("-------------------------------------")

    # --- 4. Visualisasi (Heatmap Korelasi) ---
    # Ini adalah 'Correlation Matrices (heatmaps)' dari PDF kamu
    fig = go.Figure(data=go.Heatmap(
                       z=correlation_matrix,
                       x=correlation_matrix.columns,
                       y=correlation_matrix.columns,
                       colorscale='RdBu', # Merah (negatif) ke Biru (positif)
                       zmin=-1, # Skala dari -1
                       zmax=1,  # ke +1
                       text=correlation_matrix.applymap(lambda x: f'{x:.3f}'),
                       texttemplate="%{text}",
                       textfont={"size":16}
                   ))
    
    fig.update_layout(
        title='Heatmap Korelasi: Harga BTC vs. Fed Rate',
        plot_bgcolor='#1e1e1e',
        paper_bgcolor='#1e1e1e',
        font_color='white'
    )
    
    output_html = os.path.join(SCRIPT_DIR, 'correlation_heatmap.html')
    fig.write_html(output_html)
    print(f"\n✅ Heatmap korelasi disimpan di: {output_html}")
    fig.show()

else:
    print(f"Error: Kolom 'close' atau 'DFEDTARU' tidak ditemukan di {MERGED_FILE_PATH}", file=sys.stderr)