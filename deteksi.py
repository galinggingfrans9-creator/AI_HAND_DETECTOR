
import json
import math

def analisis_tangan(data):
    points = data["landmarks"]

    if len(points) != 21:
        return {
            "jari": 0,
            "gerakan": "Landmark tidak lengkap"
        }

    # Menghitung empat jari selain ibu jari
    jumlah = 0

    jari = [
        (8, 6),    # Telunjuk
        (12, 10),  # Tengah
        (16, 14),  # Manis
        (20, 18)   # Kelingking
    ]

    for tip, pip in jari:
        if points[tip]["y"] < points[pip]["y"]:
            jumlah += 1

    # Memperkirakan apakah ibu jari terbuka
    def jarak(a, b):
        dx = points[a]["x"] - points[b]["x"]
        dy = points[a]["y"] - points[b]["y"]
        return math.sqrt(dx * dx + dy * dy)

    if jarak(4, 5) > jarak(3, 5) * 1.15:
        jumlah += 1

    # Menganalisis gerakan pergelangan tangan
    gerakan = "Diam"
    previous = data.get("previous")

    if previous:
        dx = points[0]["x"] - previous["x"]
        dy = points[0]["y"] - previous["y"]

        if abs(dx) > 0.025:
            gerakan = "Bergerak ke kanan" if dx > 0 else "Bergerak ke kiri"
        elif abs(dy) > 0.025:
            gerakan = "Bergerak ke bawah" if dy > 0 else "Bergerak ke atas"

    return {
        "jari": jumlah,
        "gerakan": gerakan
    }


def analisis_json(data_json):
    data = json.loads(data_json)
    hasil = analisis_tangan(data)
    return json.dumps(hasil)
