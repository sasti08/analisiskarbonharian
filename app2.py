import streamlit as st

# === Fungsi Perhitungan ===
def calculate_transport_emissions(distance_km, mode):
    emissions_factor = {
        'Mobil': 0.21,       # kg CO2 per km
        'Motor': 0.12,
        'Bus': 0.05,
        'Sepeda': 0.0,
        'Jalan Kaki': 0.0
    }
    return distance_km * emissions_factor.get(mode, 0)

def calculate_energy_emissions(energy_kwh):
    emissions_factor = 0.85  # kg CO2 per kWh (global average)
    return energy_kwh * emissions_factor

def calculate_food_emissions(diet):
    emissions_factor = {
        'Omnivora': 7.0,    
        'Vegetarian': 4.0,  
        'Vegan': 2.5        
    }
    return emissions_factor.get(diet, 0)

# === Dashboard Streamlit ===
st.set_page_config(page_title="Kalkulator Jejak Karbon Harian", page_icon="🌍", layout="centered")

st.title("🌍 Kalkulator Jejak Karbon Harian")
st.markdown("Aplikasi ini membantu Anda menghitung **jejak karbon harian** berdasarkan transportasi, konsumsi energi, dan pola makan.")

# Input transportasi
st.subheader("🚗 Transportasi")
distance_km = st.number_input("Masukkan jarak perjalanan (km)", min_value=0.0, step=0.5)
mode = st.selectbox("Pilih mode transportasi", ["Mobil", "Motor", "Bus", "Sepeda", "Jalan Kaki"])
transport_emissions = calculate_transport_emissions(distance_km, mode)

# Input energi
st.subheader("💡 Konsumsi Energi")
energy_kwh = st.number_input("Masukkan konsumsi listrik harian (kWh)", min_value=0.0, step=0.5)
energy_emissions = calculate_energy_emissions(energy_kwh)

# Input pola makan
st.subheader("🍽️ Pola Makan")
diet = st.radio("Pilih pola makan", ["Omnivora", "Vegetarian", "Vegan"])
food_emissions = calculate_food_emissions(diet)

# Hitung total
total_emissions = transport_emissions + energy_emissions + food_emissions

# Output hasil
st.subheader("📊 Hasil Jejak Karbon Anda")
st.write(f"**Emisi dari transportasi:** {transport_emissions:.2f} kg CO₂")
st.write(f"**Emisi dari konsumsi energi:** {energy_emissions:.2f} kg CO₂")
st.write(f"**Emisi dari pola makan:** {food_emissions:.2f} kg CO₂")
st.success(f"🌱 **Total emisi harian Anda:** {total_emissions:.2f} kg CO₂")

# Visualisasi Pie Chart
import matplotlib.pyplot as plt

labels = ['Transportasi', 'Energi', 'Pola Makan']
values = [transport_emissions, energy_emissions, food_emissions]

fig, ax = plt.subplots()
ax.pie(values, labels=labels, autopct='%1.1f%%', startangle=90)
ax.axis("equal")
st.pyplot(fig)

