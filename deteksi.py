
import json
import math


def jarak(a, b, points):
    dx = points[a]["x"] - points[b]["x"]
    dy = points[a]["y"] - points[b]["y"]

    return math.sqrt(dx * dx + dy * dy)


def analisis_tangan(data):
    points = data["landmarks"]

    if len(points) != 21:
        return {
            "jari": 0,
            "gerakan": "Landmark tidak lengkap",
            "gestur": "Tidak dikenali"
        }

    # Menghitung empat jari selain ibu jari
    jumlah = 0

    jari = [
        (8, 6),    # Telunjuk
        (12, 10),  # Jari tengah
        (16, 14),  # Jari manis
        (20, 18)   # Kelingking
    ]

    empat_terlipat = True

    for tip, pip in jari:
        if points[tip]["y"] < points[pip]["y"]:
            jumlah += 1
            empat_terlipat = False

    # Memeriksa posisi ibu jari
    ibu_terangkat = (
        points[4]["y"] < points[3]["y"]
        and points[3]["y"] < points[2]["y"]
    )

    if ibu_terangkat:
        jumlah += 1
    # Memeriksa posisi jari tengah
    tengah_terangkat = (
        points[3]["y"] < points[2]["y"]
        and points[2]["y"] < points[1]["y"]
    )

    if tengah_terangkat:
        jumlah += 1

    # Mengenali gestur tengah ke atas
    if tengah_terangkat and empat_terlipat:
        gestur = "Fuck You"
    else:
        gestur = "Belum dikenali"
        
    # Mengenali gestur jempol ke atas
    if ibu_terangkat and empat_terlipat:
        gestur = "Memberi Like Wkwkwkwk"
    else:
        gestur = "Belum dikenali"

    # Mendeteksi gerakan pergelangan tangan
    gerakan = "Diam"

    previous = data.get("previous")

    if previous:
        dx = points[0]["x"] - previous["x"]
        dy = points[0]["y"] - previous["y"]

        if abs(dx) > 0.025:
            gerakan = (
                "Ke kanan" if dx > 0
                else "Ke kiri"
            )

        elif abs(dy) > 0.025:
            gerakan = (
                "Ke bawah" if dy > 0
                else "Ke atas"
            )

    return {
        "jari": jumlah,
        "gerakan": gerakan,
        "gestur": gestur
    }


def analisis_json(data_json):
    data = json.loads(data_json)

    hasil = analisis_tangan(data)

    return json.dumps(hasil)
