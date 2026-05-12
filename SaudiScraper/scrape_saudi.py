import requests
from bs4 import BeautifulSoup
import json
import os

def scrape_university_programs(url):
    """
    Fungsi untuk mengambil data program studi dari URL kampus tertentu di Study in Saudi.
    Mengembalikan list berisi dictionary data program.
    """
    headers = {
        "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36"
    }

    try:
        response = requests.get(url, headers=headers)
        response.raise_for_status()
        
        soup = BeautifulSoup(response.text, 'html.parser')
        
        # Coba ambil nama universitas (biasanya ada di title atau h1)
        university_name = ""
        title_elem = soup.select_one("title")
        if title_elem:
            # Contoh title: "جامعة الملك عبدالعزيز - ادرس في السعودية"
            university_name = title_elem.text.split("-")[0].strip()
        
        programs_data = []
        cards = soup.select("div[onclick*='/ar/Programs/Details/']")
        
        for card in cards:
            try:
                degree_elem = card.select_one("span.border")
                degree = degree_elem.text.strip() if degree_elem else ""
                
                name_elem = card.select_one("span.line-clamp-2")
                name = name_elem.text.strip() if name_elem else ""
                name = " ".join(name.split())
                
                tags_container = card.select_one("div.flex-wrap")
                tags = []
                if tags_container:
                    tag_spans = tags_container.select("span.text-\\[12px\\]")
                    tags = [span.text.strip() for span in tag_spans]
                
                city = tags[0] if len(tags) > 0 else ""
                gender = tags[1] if len(tags) > 1 else ""
                language = tags[2] if len(tags) > 2 else ""
                student_type = tags[3] if len(tags) > 3 else ""

                import re
                
                # Ekstraksi Beasiswa (Bisa "منحة جزئية" atau "منحة كاملة" atau "مدفوع")
                scholarship_elem = card.find(string=re.compile(r"منحة|مدفوع"))
                scholarship = scholarship_elem.strip() if scholarship_elem else "-"
                
                # Ekstraksi Harga Awal (dicoret)
                original_price_elem = card.select_one("span.line-through")
                original_price = original_price_elem.text.strip() if original_price_elem else "-"
                
                # Ekstraksi Harga Saat Ini
                current_price_elem = card.select_one("span.text-\\[14px\\].font-medium.text-black")
                current_price = current_price_elem.text.strip() if current_price_elem else "-"
                
                # Gabung Harga
                if original_price != "-" and current_price != "-":
                    price = f"{current_price} (Diskon dari {original_price})"
                elif current_price != "-":
                    price = current_price
                elif original_price != "-":
                    price = original_price
                else:
                    price = "-"
                
                # Ekstraksi Durasi (mencari kata 'سنوات' atau 'سنة')
                duration_elem = card.find(string=re.compile(r"سنوات|سنة|سنوات"))
                duration = duration_elem.strip() if duration_elem else "-"

                programs_data.append({
                    "Universitas": university_name,
                    "Nama Program": name,
                    "Gelar": degree,
                    "Kota": city,
                    "Gender": gender,
                    "Bahasa": language,
                    "Tipe Mahasiswa": student_type,
                    "Beasiswa": scholarship,
                    "Biaya Kuliah": price,
                    "Durasi": duration
                })

            except Exception as e:
                continue
                
        return university_name, programs_data
        
    except Exception as e:
        print(f"Error scraping {url}: {e}")
        return "Unknown", []

if __name__ == "__main__":
    print("Memulai proses scraping banyak kampus...")

    # DAFTAR URL KAMPUS YANG INGIN DI-SCRAPE
    # Anda bisa menambahkan URL kampus lain di dalam list ini (pisahkan dengan koma)
    daftar_url_kampus = [
        "https://studyinsaudi.sa/ar/Institutions/Details/7859b87a-a4d2-43e5-962e-55c5782fc1a1", # Universitas King Abdulaziz
        # Tambahkan URL kampus lain di sini, contoh:
        # "https://studyinsaudi.sa/ar/Institutions/Details/xxxxxxxx-xxxx-xxxx-xxxx-xxxxxxxxxxxx" 
    ]
    
    semua_data = []

    for url in daftar_url_kampus:
        print(f"\nMengunduh data dari: {url}")
        nama_kampus, data_program = scrape_university_programs(url)
        
        if data_program:
            print(f"✅ Berhasil mengambil {len(data_program)} program studi dari {nama_kampus}")
            semua_data.extend(data_program) # Gabungkan ke list utama
        else:
            print(f"❌ Gagal mengambil data atau tidak ada program studi di {url}")

    # Simpan SEMUA data menjadi satu file JSON
    output_path = os.path.join(os.path.dirname(os.path.abspath(__file__)), "hasil_scrape_semua_kampus.json")
    
    with open(output_path, "w", encoding="utf-8") as f:
        json.dump(semua_data, f, ensure_ascii=False, indent=4)
        
    print("\n" + "="*50)
    print(f"SELESAI! Total berhasil mengambil {len(semua_data)} program studi dari {len(daftar_url_kampus)} kampus.")
    print(f"Data disimpan di: {output_path}")
    print("="*50 + "\n")

