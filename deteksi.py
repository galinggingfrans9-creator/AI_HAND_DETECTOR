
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

    jumlah = 0

    jari = [
        (8, 6),
        (12, 10),
        (16, 14),
        (20, 18)
    ]

    empat_terlipat = True

    for tip, pip in jari:
        if points[tip]["y"] < points[pip]["y"]:
            jumlah += 1
            empat_terlipat = False

    ibu_terangkat = (
        points[4]["y"] < points[3]["y"]
        and points[3]["y"] < points[2]["y"]
    )

    if ibu_terangkat:
        jumlah += 1

    # Mengenali kepalan tangan
    ujung_jari = [8, 12, 16, 20]
    pangkal_jari = [5, 9, 13, 17]

    jari_mengepal = all(
        jarak(tip, 0, points) <
        jarak(pangkal, 0, points)
        for tip, pangkal in zip(ujung_jari, pangkal_jari)
    )

    ibu_mengepal = (
        jarak(4, 9, points) <
        jarak(3, 9, points)
    )

    if ibu_terangkat and empat_terlipat:
        gestur = "MEMBERI LIKE WKWKWKWK"

    elif jari_mengepal and ibu_mengepal:
        gestur = "GUE TUMBUK LU"

    else:
        gestur = "Belum dikenali"

    # Mendeteksi gerakan tangan
    gerakan = "Diam"
    previous = data.get("previous")

    if previous:
        dx = points[0]["x"] - previous["x"]
        dy = points[0]["y"] - previous["y"]

        if abs(dx) > 0.025:
            gerakan = "Ke kanan" if dx > 0 else "Ke kiri"

        elif abs(dy) > 0.025:
            gerakan = "Ke bawah" if dy > 0 else "Ke atas"

    return {
        "jari": jumlah,
        "gerakan": gerakan,
        "gestur": gestur
    }


def analisis_json(data_json):
    data = json.loads(data_json)
    hasil = analisis_tangan(data)
    return json.dumps(hasil)
