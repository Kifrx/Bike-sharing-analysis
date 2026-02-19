import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
import streamlit as st


sns.set_theme(style="whitegrid")
st.set_page_config(page_title="Bike Sharing Dashboard", layout="wide")

# Load Data 
@st.cache_data
def load_data():
    day_df = pd.read_csv("dashboard/day_data.csv")
    hour_df = pd.read_csv("dashboard/hour_data.csv")

    day_df["date"] = pd.to_datetime(day_df["date"])
    hour_df["date"] = pd.to_datetime(hour_df["date"])
    
    return day_df, hour_df

day_df, hour_df = load_data()

# Sidebar
with st.sidebar:
    st.title("Bike Sharing")
    st.markdown("Dashboard Analisis Data")
    
    # Mengambil rentang tanggal
    min_date = day_df["date"].min()
    max_date = day_df["date"].max()
    
    date_range = st.date_input(
        label='Pilih Rentang Waktu',
        min_value=min_date,
        max_value=max_date,
        value=[min_date, max_date]
    )

# Cek user memilih 2 tanggal 
if len(date_range) == 2:
    start_date, end_date = date_range
else:
    st.warning("Silakan pilih tanggal akhir (End Date) pada kalender.")
    st.stop() 

# filter tanggal 
main_day_df = day_df[(day_df["date"] >= pd.to_datetime(start_date)) & 
                     (day_df["date"] <= pd.to_datetime(end_date))]

main_hour_df = hour_df[(hour_df["date"] >= pd.to_datetime(start_date)) & 
                       (hour_df["date"] <= pd.to_datetime(end_date))]


# Halaman utama
st.header("Bike Sharing Analytics Dashboard")
st.markdown("Analisis Peminjaman Sepeda: Casual vs Registered")

#  Metrik Utama  
col1, col2, col3 = st.columns(3)
with col1:
    total_rentals = main_day_df['count'].sum()
    st.metric("Total Penyewaan Sepeda", value=f"{total_rentals:,}")
with col2:
    total_registered = main_day_df['registered'].sum()
    st.metric("Total Pengguna Registered", value=f"{total_registered:,}")
with col3:
    total_casual = main_day_df['casual'].sum()
    st.metric("Total Pengguna Casual", value=f"{total_casual:,}")

st.markdown("---")

#  Visualisasi chart pertanyaan 1 & 2 
col_left, col_right = st.columns(2)

with col_left:
    st.subheader("1. Penyewa Sepeda di tiap musim")
    season_user_type = main_day_df.groupby('season')[['registered', 'casual']].mean()
    
    fig1, ax1 = plt.subplots(figsize=(10, 6))
    season_user_type.plot(kind='bar', stacked=True, ax=ax1, color=['#2ca02c', '#ff7f0e'])
    ax1.set_xlabel("Musim")
    ax1.set_ylabel("Rata-rata Penyewaan Harian")
    ax1.set_xticks([0, 1, 2, 3])
    ax1.set_xticklabels(['Spring', 'Summer', 'Fall', 'Winter'], rotation=0)
    ax1.legend(['Registered (Member)', 'Casual (Non-Member)'])
    st.pyplot(fig1)

with col_right:
    st.subheader("2. Pengaruh hari kerja dan musim")
    fig2, ax2 = plt.subplots(figsize=(10, 6))
    sns.barplot(
        data=main_day_df, x='season', y='count', hue='workingday', 
        palette=["#ff9999", '#66b3ff'], errorbar=None, ax=ax2
    )
    ax2.set_xlabel("Musim")
    ax2.set_ylabel("Rata-rata Penyewaan Harian")
    ax2.set_xticks([0, 1, 2, 3])
    ax2.set_xticklabels(['Spring', 'Summer', 'Fall', 'Winter'],rotation=0)
    handles, labels = ax2.get_legend_handles_labels()
    ax2.legend(handles=handles, labels=['Libur / Weekend', 'Hari Kerja'], title='Kategori Hari')
    st.pyplot(fig2)


# Visualisasi chart pertanyaan 3 
st.markdown("---")
st.subheader("3. Perbedaan Waktu Favorit: Casual vs Registered")


time_user_df = main_hour_df.groupby('time_category')[['casual', 'registered']].mean().reset_index()
melted_time = time_user_df.melt(id_vars='time_category', value_vars=['casual', 'registered'], var_name='user_type', value_name='count')
waktu_order = ['Pagi', 'Siang', 'Sore', 'Malam']

fig3, ax3 = plt.subplots(figsize=(14, 6))
sns.barplot(
    data=melted_time, x='time_category', y='count', hue='user_type',
    order=waktu_order, palette=['#ff7f0e', '#2ca02c'], ax=ax3
)
ax3.set_xlabel("Kategori Waktu")
ax3.set_ylabel("Rata-rata Penyewaan per Jam")
ax3.legend(title='Tipe Pengguna', labels=['Casual (Non-Member)', 'Registered (Member)'])
st.pyplot(fig3)
