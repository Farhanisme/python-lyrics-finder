import lyricsgenius
import os

# Ganti dengan Client Access Token dari Genius
genius_api_token = "PASTE_CLIENT_ACCESS_TOKEN_ANDA_DI_SINI"

# Inisialisasi library dengan token
genius = lyricsgenius.Genius(genius_api_token)

# Fungsi Utama
def cari_lirik():
    
    # Hapus output lama agar tampilan bersih (opsional)
    os.system('cls' if os.name == 'nt' else 'clear')

    print("🎤 Selamat Datang di Pencari Lirik!")
    print("---------------------------------")
    
    # Meminta judul lagu dan nama artis untuk hasil yang lebih akurat
    judul_lagu = input("Masukkan judul lagu: ")
    nama_artis = input("Masukkan nama artis: ")

    print(f"\n🔎 Mencari lirik untuk '{judul_lagu}' oleh {nama_artis}...")

    try:
        # Mencari lagu menggunakan library
        song = genius.search_song(judul_lagu, nama_artis)

        if song:
            print("\n" + "="*50)
            print(f"🎵 Lirik: {song.title} - {song.artist}")
            print("="*50 + "\n")
            print(song.lyrics)
        else:
            print("\n❌ Maaf, lirik tidak ditemukan. Periksa kembali judul dan nama artis.")

    except Exception as e:
        print(f"\n❌ Terjadi kesalahan saat menghubungi API: {e}")

# Jalankan Program
if __name__ == "__main__":
    cari_lirik()