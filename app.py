import random

import streamlit as st

st.set_page_config(page_title="Kuis Dasar-Dasar TI", page_icon="💻")

# ---------------------------------------------------------------
# BANK SOAL (tambah atau ubah sesuai kebutuhan, formatnya sama)
# ---------------------------------------------------------------
SOAL = [
    {
        "q": "Apa kepanjangan dari CPU?",
        "opsi": ["Central Processing Unit", "Computer Personal Unit",
                 "Central Program Utility", "Control Processing Union"],
        "jawaban": "Central Processing Unit",
        "penjelasan": "CPU adalah otak komputer yang mengolah instruksi dan data.",
    },
    {
        "q": "Manakah yang termasuk perangkat input?",
        "opsi": ["Monitor", "Printer", "Keyboard", "Speaker"],
        "jawaban": "Keyboard",
        "penjelasan": "Keyboard dipakai untuk memasukkan data ke komputer. Monitor, printer, dan speaker adalah perangkat output.",
    },
    {
        "q": "Satuan terkecil data dalam komputer adalah...",
        "opsi": ["Byte", "Bit", "Kilobyte", "Megabyte"],
        "jawaban": "Bit",
        "penjelasan": "Bit (binary digit) bernilai 0 atau 1. 8 bit = 1 byte.",
    },
    {
        "q": "Contoh sistem operasi adalah...",
        "opsi": ["Microsoft Word", "Google Chrome", "Linux", "Photoshop"],
        "jawaban": "Linux",
        "penjelasan": "Linux adalah sistem operasi. Yang lain adalah aplikasi.",
    },
    {
        "q": "Memori yang isinya hilang saat komputer dimatikan disebut...",
        "opsi": ["ROM", "RAM", "Hard disk", "SSD"],
        "jawaban": "RAM",
        "penjelasan": "RAM bersifat volatile, jadi datanya hilang ketika daya mati.",
    },
    {
        "q": "Apa kepanjangan dari WWW?",
        "opsi": ["World Wide Web", "World Web Wire", "Wide World Web", "Web World Wide"],
        "jawaban": "World Wide Web",
        "penjelasan": "WWW adalah sistem informasi berbasis hyperlink yang diakses lewat internet.",
    },
    {
        "q": "Protokol yang digunakan untuk mengakses halaman web adalah...",
        "opsi": ["FTP", "SMTP", "HTTP", "SSH"],
        "jawaban": "HTTP",
        "penjelasan": "HTTP (HyperText Transfer Protocol) dipakai browser untuk meminta halaman web. Versi amannya HTTPS.",
    },
    {
        "q": "Sistem bilangan yang digunakan komputer secara internal adalah...",
        "opsi": ["Desimal", "Oktal", "Biner", "Romawi"],
        "jawaban": "Biner",
        "penjelasan": "Komputer bekerja dengan sinyal hidup/mati, yang direpresentasikan sebagai 1 dan 0 (biner).",
    },
    {
        "q": "Software yang dibuat untuk merusak atau membahayakan sistem disebut...",
        "opsi": ["Freeware", "Malware", "Firmware", "Shareware"],
        "jawaban": "Malware",
        "penjelasan": "Malware (malicious software) mencakup virus, worm, trojan, ransomware, dll.",
    },
    {
        "q": "Perangkat yang menghubungkan jaringan lokal ke internet dan meneruskan paket data adalah...",
        "opsi": ["Router", "Keyboard", "Scanner", "Webcam"],
        "jawaban": "Router",
        "penjelasan": "Router mengarahkan paket data antar jaringan, misalnya jaringan rumah ke internet.",
    },
]


# ---------------------------------------------------------------
# STATE
# ---------------------------------------------------------------
def mulai_kuis(jumlah):
    daftar = random.sample(SOAL, k=jumlah)
    soal_acak = []
    for s in daftar:
        opsi = s["opsi"][:]
        random.shuffle(opsi)
        soal_acak.append({**s, "opsi": opsi})
    st.session_state.soal = soal_acak
    st.session_state.i = 0
    st.session_state.skor = 0
    st.session_state.sudah_jawab = False
    st.session_state.riwayat = []
    st.session_state.status = "main"


def ke_awal():
    st.session_state.status = "awal"


if "status" not in st.session_state:
    st.session_state.status = "awal"

st.title("💻 Kuis Dasar-Dasar Teknologi Informasi")

# ---------------------------------------------------------------
# HALAMAN AWAL
# ---------------------------------------------------------------
if st.session_state.status == "awal":
    st.write("Uji pemahaman Anda tentang dasar-dasar TI lewat soal pilihan ganda. "
             "Setiap jawaban benar bernilai 10 poin.")
    nama = st.text_input("Nama", key="nama", placeholder="Masukkan nama Anda")
    jumlah = st.slider("Jumlah soal", 3, len(SOAL), len(SOAL))
    if st.button("Mulai Kuis", type="primary"):
        mulai_kuis(jumlah)
        st.rerun()

# ---------------------------------------------------------------
# HALAMAN SOAL
# ---------------------------------------------------------------
elif st.session_state.status == "main":
    soal = st.session_state.soal
    i = st.session_state.i
    total = len(soal)
    s = soal[i]

    st.progress(i / total, text=f"Soal {i + 1} dari {total}")
    st.subheader(s["q"])

    pilihan = st.radio(
        "Pilih jawaban:",
        s["opsi"],
        index=None,
        key=f"radio_{i}",
        disabled=st.session_state.sudah_jawab,
    )

    if not st.session_state.sudah_jawab:
        if st.button("Jawab", disabled=pilihan is None):
            benar = pilihan == s["jawaban"]
            if benar:
                st.session_state.skor += 1
            st.session_state.riwayat.append(
                {"q": s["q"], "jawabanmu": pilihan, "benar": s["jawaban"], "ok": benar}
            )
            st.session_state.sudah_jawab = True
            st.rerun()
    else:
        terakhir = st.session_state.riwayat[-1]
        if terakhir["ok"]:
            st.success("✅ Benar! +10 poin")
        else:
            st.error(f"❌ Salah. Jawaban yang benar: **{s['jawaban']}**")
        st.info(s["penjelasan"])

        label = "Soal berikutnya" if i + 1 < total else "Lihat hasil"
        if st.button(label, type="primary"):
            if i + 1 < total:
                st.session_state.i += 1
                st.session_state.sudah_jawab = False
            else:
                st.session_state.status = "hasil"
            st.rerun()

    st.caption(f"Skor sementara: {st.session_state.skor * 10}")

# ---------------------------------------------------------------
# HALAMAN HASIL
# ---------------------------------------------------------------
elif st.session_state.status == "hasil":
    total = len(st.session_state.soal)
    benar = st.session_state.skor
    nilai = round(benar / total * 100)
    nama = st.session_state.get("nama", "").strip() or "Peserta"

    st.header(f"Hasil kuis {nama}")
    c1, c2, c3 = st.columns(3)
    c1.metric("Benar", f"{benar}/{total}")
    c2.metric("Salah", total - benar)
    c3.metric("Nilai", nilai)

    if nilai == 100:
        st.balloons()
        st.success("Sempurna! 🎉")
    elif nilai >= 70:
        st.success("Bagus, pemahaman Anda sudah baik.")
    elif nilai >= 50:
        st.warning("Lumayan, masih perlu dipelajari lagi.")
    else:
        st.error("Perlu belajar lagi, coba ulang kuisnya.")

    with st.expander("Lihat pembahasan"):
        for n, r in enumerate(st.session_state.riwayat, start=1):
            ikon = "✅" if r["ok"] else "❌"
            st.markdown(f"**{n}. {r['q']}** {ikon}")
            st.write(f"Jawaban Anda: {r['jawabanmu']}")
            if not r["ok"]:
                st.write(f"Jawaban benar: {r['benar']}")

    col_a, col_b = st.columns(2)
    if col_a.button("Ulangi kuis", type="primary"):
        mulai_kuis(total)
        st.rerun()
    col_b.button("Kembali ke awal", on_click=ke_awal)
