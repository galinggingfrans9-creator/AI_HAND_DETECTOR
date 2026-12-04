
import math

def hitung_jarak(a, b):
    return math.sqrt(
        (a["x"] - b["x"]) ** 2 +
        (a["y"] - b["y"]) ** 2
    )


def analisis_tangan(data):
    titik = data["landmarks"]

    if len(titik) != 21:
        return {
            "jari": 0,
            "gerakan": "Data tangan tidak valid"
        }

    jumlah = 0

    # Mendeteksi empat jari utama
    for ujung, tengah in [
        (8, 6), (12, 10), (16, 14), (20, 18)
    ]:
        if titik[ujung]["y"] < titik[tengah]["y"]:
            jumlah += 1

    # Memperkirakan ibu jari
    if hitung_jarak(titik[4], titik[5]) > hitung_jarak(titik[3], titik[5]) * 1.15:
        jumlah += 1

    # Membaca gerakan berdasarkan posisi pergelangan
    gerakan = "Diam"

    sebelumnya = data.get("previous")

    if sebelumnya:
        dx = titik[0]["x"] - sebelumnya["x"]
        dy = titik[0]["y"] - sebelumnya["y"]

        if abs(dx) > 0.025 or abs(dy) > 0.025:
            if abs(dx) > abs(dy):
                gerakan = "Kanan" if dx > 0 else "Kiri"
            else:
                gerakan = "Bawah" if dy > 0 else "Atas"

    return {
        "jari": jumlah,
        "gerakan": gerakan
    }
