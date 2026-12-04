
import json
import math


def distance(a, b, points):
    dx = points[a]["x"] - points[b]["x"]
    dy = points[a]["y"] - points[b]["y"]
    dz = points[a]["z"] - points[b]["z"]
    return math.sqrt(dx*dx + dy*dy + dz*dz)


def is_extended(tip, pip, points):
    return points[tip]["y"] < points[pip]["y"]


def analisis_tangan(data):
    points = data["landmarks"]

    if len(points) != 21:
        return {
            "jari": 0,
            "gerakan": "Landmark tidak lengkap",
            "gestur": "Tidak dikenali"
        }

    # Status empat jari
    index = is_extended(8, 6, points)
    middle = is_extended(12, 10, points)
    ring = is_extended(16, 14, points)
    pinky = is_extended(20, 18, points)

    # Status ibu jari
    thumb = (
        distance(4, 5, points) >
        distance(3, 5, points) * 1.15
    )

    jumlah = sum([thumb, index, middle, ring, pinky])

    gestur = "Tidak dikenali"

    # THUMBS UP
    if thumb and not index and not middle and not ring and not pinky:
        gestur = "THUMBS UP!"

    # FIST
    elif not thumb and not index and not middle and not ring and not pinky:
        gestur = "FIST!"

    # PEACE
    elif index and middle and not ring and not pinky:
        gestur = "PEACE!"

    # OPEN PALM
    elif thumb and index and middle and ring and pinky:
        gestur = "OPEN PALM!"

    # OK - perkiraan berdasarkan kedekatan ibu jari dan telunjuk
    elif (
        distance(4, 8, points) < 0.07
        and middle and ring and pinky
    ):
        gestur = "OK!"

    # ROCK
    elif index and not middle and not ring and pinky:
        gestur = "ROCK!"

    # ONE FINGER
    elif index and not middle and not ring and not pinky:
        gestur = "ONE FINGER!"

    # CALL ME
    elif thumb and pinky and not index and not middle and not ring:
        gestur = "CALL ME!"

    # Mendeteksi gerakan pergelangan tangan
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
